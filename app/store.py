
from app.database import get_connection

def store_chunks(chunks, document_id=None):
    with get_connection() as conn:
        with conn.cursor() as cur:
            for chunk in chunks:
                cur.execute(
                    """
                    INSERT INTO document_chunks
                    (document_id, text, document_name, page_number, chunk_index, embedding, category)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        document_id,
                        chunk["text"],
                        chunk["document_name"],
                        chunk["page_number"],
                        chunk["chunk_index"],
                        chunk["embedding"].tolist(),
                        chunk["category"]
                    )
                )

    print(f"Successfully stored {len(chunks)} chunks!")
