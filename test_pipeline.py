from app.pipeline import process_pdf

chunks = process_pdf("documents/sample.pdf", "admissions")

print("Total chunks:", len(chunks))

for chunk in chunks[:3]:
    print("\n----------------------")
    print("Document:", chunk["document_name"])
    print("Page:", chunk["page_number"])
    print("Chunk index:", chunk["chunk_index"])
    print("Text:", chunk["text"][:200])
    print("Embedding dimensions:", len(chunk["embedding"]))