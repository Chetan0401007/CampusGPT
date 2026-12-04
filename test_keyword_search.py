
from app.retrieval import keyword_search

query = "admission"

results = keyword_search(
    query,
    top_k=3,
    category="admissions"
)

print("\nKeyword Search Results:\n")

for result in results:
    text, document, page, rank = result

    print("Document:", document)
    print("Page:", page)
    print("Keyword Rank:", round(rank, 4))
    print("Content:", text)
    print("-" * 60)
