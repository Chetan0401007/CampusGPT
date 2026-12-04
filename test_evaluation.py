from evaluation import (
    precision_at_k,
    recall_at_k,
    reciprocal_rank,
    mean_reciprocal_rank
)

results = [
    [1, 0, 1, 0, 1],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 1, 0]
]

print("Precision@5:", precision_at_k(results[0], 5))

print("Recall@5:", recall_at_k(results[0], 5, 4))

print("Reciprocal Rank:", reciprocal_rank(results[0]))

print("Mean Reciprocal Rank:", mean_reciprocal_rank(results))