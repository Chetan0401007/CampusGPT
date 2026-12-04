from pathlib import Path
from app.ingestion import extract_pdf
from app.chunking import chunk_text
from app.embeddings import generate_embeddings


def process_pdf(file_path, category):
    pages = extract_pdf(file_path)

    all_chunks = []

    for page in pages:
        chunks = chunk_text(page["text"])

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "document_name": Path(file_path).name,
                "page_number": page["page_number"],
                "chunk_index": len(all_chunks),
                "category": category
            })

    texts = [chunk["text"] for chunk in all_chunks]

    if texts:
        embeddings = generate_embeddings(texts)

        for chunk, embedding in zip(all_chunks, embeddings):
            chunk["embedding"] = embedding

    return all_chunks