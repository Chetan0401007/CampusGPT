from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How do I register for college placements?",
    "What is the procedure for campus recruitment?",
    "What is the capital of France?"
]

embeddings = model.encode(sentences)

similarity_1 = util.cos_sim(embeddings[0], embeddings[1])
similarity_2 = util.cos_sim(embeddings[0], embeddings[2])

print("Similar sentences:", similarity_1.item())
print("Different sentences:", similarity_2.item())