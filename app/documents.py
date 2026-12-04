"""Document administration and safe upload helpers for CampusGPT."""

from __future__ import annotations

import os
import uuid
from pathlib import Path

from app.database import get_connection
from app.pipeline import process_pdf
from app.store import store_chunks

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "data/uploads")).resolve()
MAX_UPLOAD_BYTES = 20 * 1024 * 1024


def _safe_upload_path(stored_name: str) -> Path:
    path = (UPLOAD_DIR / stored_name).resolve()
    if path.parent != UPLOAD_DIR:
        raise ValueError("Invalid stored upload path.")
    return path


def save_and_ingest_upload(uploaded_file, category: str) -> tuple[int, int]:
    """Validate a Streamlit upload, persist it, and add its chunks to the index."""
    filename = Path(uploaded_file.name).name
    if not filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF files can be uploaded.")

    data = uploaded_file.getvalue()
    if not data or len(data) > MAX_UPLOAD_BYTES:
        raise ValueError("The PDF must be between 1 byte and 20 MB.")
    if not data.startswith(b"%PDF-"):
        raise ValueError("The uploaded file is not a valid PDF.")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored_name = f"{uuid.uuid4().hex}.pdf"
    path = _safe_upload_path(stored_name)
    path.write_bytes(data)

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """INSERT INTO documents (original_name, stored_name, category)
                       VALUES (%s, %s, %s) RETURNING id""",
                    (filename, stored_name, category),
                )
                document_id = cur.fetchone()[0]

        chunks = process_pdf(str(path), category)
        if not chunks:
            raise ValueError("No readable text was found in this PDF.")
        store_chunks(chunks, document_id=document_id)

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE documents SET status = 'ready', chunk_count = %s WHERE id = %s",
                    (len(chunks), document_id),
                )
        return document_id, len(chunks)
    except Exception as exc:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """UPDATE documents SET status = 'failed', error_message = %s
                       WHERE stored_name = %s""",
                    (str(exc)[:500], stored_name),
                )
        path.unlink(missing_ok=True)
        raise


def list_documents():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id, original_name, category, status, chunk_count, created_at, error_message
                   FROM documents ORDER BY created_at DESC"""
            )
            return cur.fetchall()


def list_categories():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT DISTINCT category FROM document_chunks WHERE category IS NOT NULL ORDER BY category")
            return [row[0] for row in cur.fetchall()]


def delete_document(document_id: int) -> str:
    """Remove one managed document and its chunks. Never accepts a filesystem path."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT stored_name FROM documents WHERE id = %s FOR UPDATE", (document_id,))
            row = cur.fetchone()
            if not row:
                raise ValueError("Document not found.")
            stored_name = row[0]
            cur.execute("DELETE FROM documents WHERE id = %s", (document_id,))

    _safe_upload_path(stored_name).unlink(missing_ok=True)
    return stored_name
