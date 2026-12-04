
from app.embeddings import generate_embedding
from app.database import get_connection

text = "Students must submit their admission application form before the deadline."

embedding = generate_embedding(text)

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO document_chunks
            (text, document_name, page_number, chunk_index, embedding, category)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                text,
                "admission_guide.pdf",
                1,
                0,
                embedding.tolist(),
                "admissions"
            )
        )

print("Test chunk inserted successfully!")
