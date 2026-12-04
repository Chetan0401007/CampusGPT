from app.retrieval import hybrid_search
from app.reranking import rerank_chunks

query = "What documents are required for admission?"

candidates = hybrid_search(
    query,
    top_k=10,
    category="admissions"
)

results = rerank_chunks(
    query,
    candidates,
    top_k=3
)

print("\nReranked Results:\n")

for text, document, page, rrf_score, rerank_score in results:
    print("Document:", document)
    print("Page:", page)
    print("RRF Score:", round(rrf_score, 6))
    print("Rerank Score:", round(rerank_score, 4))
    print("Content:", text)
    print("-" * 60)