from app.embeddings import generate_embedding

text = "Students can register for college placements."

embedding = generate_embedding(text)

print("Embedding:", embedding)
print("Dimensions:", len(embedding))