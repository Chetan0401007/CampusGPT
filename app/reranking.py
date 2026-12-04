from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_chunks(query, candidates, top_k=3):
    pairs = [(query, result[0]) for result in candidates]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(candidates, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    return [
        (*chunk, float(score))
        for chunk, score in ranked[:top_k]
    ]