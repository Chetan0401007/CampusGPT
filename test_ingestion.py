from app.ingestion import extract_pdf

pdf_path = "documents/sample.pdf"

pages = extract_pdf(pdf_path)

print("Total pages:", len(pages))

for page in pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"][:500])