"""Step 2: split documents into overlapping chunks.

Strategy: split each document into paragraphs, then pack whole sentences into
chunks of at most CHUNK_SIZE words. Consecutive chunks share ~CHUNK_OVERLAP words
so a fact that sits on a boundary is not lost. The document title is prepended
to every chunk so each chunk keeps its context (e.g. "Annual Leave: ...").
"""
import re
from dataclasses import dataclass

from .loader import Document


@dataclass
class Chunk:
    id: int
    source: str
    title: str
    text: str


_SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")


def _sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENT_SPLIT.split(text) if s.strip()]


def chunk_document(doc: Document, chunk_size: int, overlap: int) -> list[str]:
    sentences = _sentences(doc.text)
    chunks, current = [], []
    for sent in sentences:
        n_words = len(sent.split())
        if current and sum(len(s.split()) for s in current) + n_words > chunk_size:
            chunks.append(" ".join(current))
            # keep the last sentences (up to `overlap` words) as overlap
            tail, count = [], 0
            for s in reversed(current):
                count += len(s.split())
                if count > overlap:
                    break
                tail.insert(0, s)
            current = tail
        current.append(sent)
    if current:
        chunks.append(" ".join(current))
    return chunks


def chunk_documents(docs: list[Document], chunk_size: int, overlap: int) -> list[Chunk]:
    out = []
    for doc in docs:
        for piece in chunk_document(doc, chunk_size, overlap):
            out.append(Chunk(id=len(out), source=doc.source, title=doc.title,
                             text=f"{doc.title}: {piece}"))
    return out
