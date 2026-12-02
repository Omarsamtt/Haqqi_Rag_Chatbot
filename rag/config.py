"""Central configuration. Change values here (or via environment variables)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"                 # knowledge base documents
INDEX_PATH = ROOT / "index" / "index.npz"  # cached chunk embeddings

# Chunking
CHUNK_SIZE = 120     # max words per chunk
CHUNK_OVERLAP = 30   # words shared between consecutive chunks

# Retrieval
TOP_K = 4
MIN_SCORE = 0.25     # chunks below this cosine similarity are ignored

# Models (Hugging Face)
EMBED_MODEL = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
LLM_MODEL = os.getenv("LLM_MODEL", "Qwen/Qwen2.5-1.5B-Instruct")
MAX_NEW_TOKENS = int(os.getenv("MAX_NEW_TOKENS", "300"))
