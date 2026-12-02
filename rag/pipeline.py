"""Glue code: build/load the index and answer questions with or without RAG.

    question -> embed -> cosine similarity vs all chunks -> top-k chunks
             -> prompt(context + question) -> LLM -> answer (+ cited sources)
"""
import json
from dataclasses import dataclass, asdict

import numpy as np

from . import config
from .chunker import Chunk, chunk_documents
from .embedder import Embedder
from .llm import LLM, NO_RAG_SYSTEM, RAG_SYSTEM, build_rag_prompt
from .loader import load_documents
from .retriever import cosine_similarity, top_k


@dataclass
class Retrieved:
    chunk: Chunk
    score: float


class RAGPipeline:
    def __init__(self, load_llm: bool = True):
        self.embedder = Embedder(config.EMBED_MODEL)
        self.chunks, self.embeddings = self._load_or_build_index()
        self.llm = LLM(config.LLM_MODEL, config.MAX_NEW_TOKENS) if load_llm else None

    # ---------- indexing ----------
    def _load_or_build_index(self):
        docs_mtime = max(p.stat().st_mtime for p in config.DATA_DIR.iterdir())
        if config.INDEX_PATH.exists() and config.INDEX_PATH.stat().st_mtime > docs_mtime:
            data = np.load(config.INDEX_PATH, allow_pickle=False)
            meta = json.loads(str(data["meta"]))
            if meta["embed_model"] == config.EMBED_MODEL:
                return [Chunk(**c) for c in meta["chunks"]], data["embeddings"]
        return self.build_index()

    def build_index(self):
        docs = load_documents(config.DATA_DIR)
        chunks = chunk_documents(docs, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
        embeddings = self.embedder.encode([c.text for c in chunks])
        config.INDEX_PATH.parent.mkdir(exist_ok=True)
        meta = {"embed_model": config.EMBED_MODEL, "chunks": [asdict(c) for c in chunks]}
        np.savez(config.INDEX_PATH, embeddings=embeddings, meta=json.dumps(meta))
        return chunks, embeddings

    # ---------- retrieval ----------
    def retrieve(self, question: str, k: int = config.TOP_K) -> list[Retrieved]:
        q_vec = self.embedder.encode([question])[0]
        scores = cosine_similarity(q_vec, self.embeddings)
        return [Retrieved(self.chunks[i], float(scores[i])) for i in top_k(scores, k)
                if scores[i] >= config.MIN_SCORE]

    # ---------- generation ----------
    def answer_with_rag(self, question: str, k: int = config.TOP_K):
        hits = self.retrieve(question, k)
        if not hits:
            return ("I couldn't find anything about this in my labour-law documents. "
                    "Please contact your local labour office."), hits
        prompt = build_rag_prompt(question, [h.chunk.text for h in hits])
        return self.llm.chat(RAG_SYSTEM, prompt), hits

    def answer_without_rag(self, question: str) -> str:
        return self.llm.chat(NO_RAG_SYSTEM, question)
