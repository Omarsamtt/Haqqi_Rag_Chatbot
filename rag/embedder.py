"""Step 3: turn text into dense vectors (embeddings) with a pretrained
sentence-transformer model. Each chunk / question becomes a 384-dim vector."""
import numpy as np


class Embedder:
    def __init__(self, model_name: str):
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(model_name, device="cpu")

    def encode(self, texts: list[str]) -> np.ndarray:
        # We do NOT normalise here; cosine similarity is computed by hand in NumPy.
        return np.asarray(self.model.encode(texts, batch_size=32, show_progress_bar=False),
                          dtype=np.float32)
