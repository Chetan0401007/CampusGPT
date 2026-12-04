from app.ingestion import extract_pdf
from app.chunking import recursive_chunking

pages = extract_pdf("documents/sample.pdf")

text = pages[0]["text"]

chunks = recursive_chunking(text, chunk_size=300)

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
    print("Characters:", len(chunk))