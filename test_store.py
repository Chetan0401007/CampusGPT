
from app.pipeline import process_pdf
from app.store import store_chunks

chunks = process_pdf("documents/sample.pdf","admissions")

store_chunks(chunks)
