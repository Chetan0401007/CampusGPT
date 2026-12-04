
from app.retrieval import hybrid_search

query = "admission application deadline"

results = hybrid_search(
    query,
    top_k=3,
    category="admissions"
)

print("\nHybrid Search Results:\n")

for result in results:
    text, document, page, score = result

    print("Document:", document)
    print("Page:", page)
    print("RRF Score:", round(score, 6))
    print("Content:", text)
    print("-" * 60)
