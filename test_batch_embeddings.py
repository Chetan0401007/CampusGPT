from app.embeddings import generate_embeddings

texts = [
    "Students can register for placements.",
    "The library opens at 9 AM.",
    "College clubs organize events."
]

embeddings = generate_embeddings(texts)

print("Shape:", embeddings.shape)
print("First embedding dimensions:", len(embeddings[0]))