
from app.ingestion import extract_pdf
from app.chunking import chunk_text

pages = extract_pdf("documents/sample.pdf")

text = pages[0]["text"]

for size in [100, 300, 500]:
    chunks = chunk_text(text, chunk_size=size, overlap=20)

    print(f"\n{'=' * 40}")
    print(f"CHUNK SIZE: {size}")
    print(f"TOTAL CHUNKS: {len(chunks)}")

    for i, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {i}:")
        print(chunk)
