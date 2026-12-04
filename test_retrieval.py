
from app.retrieval import search_chunks

query = "How can I get admitted into this college?"

results = search_chunks(query, top_k=1,category="placements")

print("\nSearch results:\n")

for result in results:
    text, document, page, distance = result

    print("Document:", document)
    print("Page:", page)
    print("Cosine distance:", round(distance, 4))
    print("Content:", text)
    print("-" * 60)
