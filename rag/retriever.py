"""Step 4: cosine similarity + Top-K retrieval, implemented with NumPy only.

cosine(q, d) = (q . d) / (||q|| * ||d||)
"""
import numpy as np


def cosine_similarity(query_vec: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Cosine similarity between one query vector (dim,) and every row of
    `matrix` (n, dim). Returns an array of n scores in [-1, 1]."""
    dot = matrix @ query_vec                          # (n,) dot products
    norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(query_vec)
    return dot / np.maximum(norms, 1e-10)             # avoid division by zero


def top_k(scores: np.ndarray, k: int) -> np.ndarray:
    """Indices of the k highest scores, best first."""
    k = min(k, len(scores))
    idx = np.argpartition(-scores, k - 1)[:k]         # O(n) partial selection
    return idx[np.argsort(-scores[idx])]              # sort only the k winners
