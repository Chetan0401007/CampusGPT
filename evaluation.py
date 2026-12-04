def precision_at_k(relevant, k):
    retrieved = relevant[:k]
    return sum(retrieved) / k


def recall_at_k(relevant, k, total_relevant):
    retrieved = relevant[:k]
    return sum(retrieved) / total_relevant


def reciprocal_rank(relevant):
    for rank, is_relevant in enumerate(relevant, start=1):
        if is_relevant:
            return 1 / rank
    return 0


def mean_reciprocal_rank(results):
    scores = [reciprocal_rank(result) for result in results]
    return sum(scores) / len(scores)