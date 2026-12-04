
from app.database import get_connection
from app.embeddings import generate_embedding
from pgvector import Vector


def search_chunks(query, top_k=1, category = None):
    query_embedding = generate_embedding(query)
    query_vector = Vector(query_embedding.tolist())

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                
SELECT text, document_name, page_number,
       embedding <=> %s AS distance
FROM document_chunks
WHERE (%s::text IS NULL OR category = %s)
ORDER BY distance
LIMIT %s;

                """,
                (query_vector,category, category,  top_k)
            )

            results = cur.fetchall()

    return results

def keyword_search(query, top_k=3, category=None):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT text, document_name, page_number,
                       ts_rank(
                           to_tsvector('english', text),
                           to_tsquery('english', replace(plainto_tsquery('english', %s)::text, ' & ', ' | '))
                       ) AS rank
                FROM document_chunks
                WHERE to_tsvector('english', text)
                      @@ to_tsquery('english', replace(plainto_tsquery('english', %s)::text, ' & ', ' | '))
                  AND (%s::text IS NULL OR category = %s)
                ORDER BY rank DESC
                LIMIT %s;
                """,
                (query, query, category, category, top_k)
            )

            results = cur.fetchall()

    return results

def hybrid_search(query, top_k=3, category=None):
    semantic_results = search_chunks(
        query, top_k=top_k, category=category
    )

    keyword_results = keyword_search(
        query, top_k=top_k, category=category
    )

    scores = {}
    chunks = {}

    k = 60

    for rank, result in enumerate(semantic_results, start=1):
        text, document, page, distance = result
        key = (document, page, text)

        scores[key] = scores.get(key, 0) + 1 / (k + rank)
        chunks[key] = (text, document, page)

    for rank, result in enumerate(keyword_results, start=1):
        text, document, page, keyword_rank = result
        key = (document, page, text)

        scores[key] = scores.get(key, 0) + 1 / (k + rank)
        chunks[key] = (text, document, page)

    ranked_results = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    return [
        (*chunks[key], scores[key])
        for key in ranked_results[:top_k]
    ]
