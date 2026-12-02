"""Step-by-step demo of the whole RAG pipeline on ONE question.
Run:  python walkthrough.py "your question"
Prints what happens at every step: load -> chunk -> embed -> cosine -> top-k -> prompt -> LLM.
"""
import sys
import numpy as np

from rag import config
from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import Embedder
from rag.retriever import cosine_similarity, top_k
from rag.llm import LLM, RAG_SYSTEM, build_rag_prompt

question = sys.argv[1] if len(sys.argv) > 1 else "How many days of annual leave do I get after 10 years?"
line = lambda t: print("\n" + "=" * 70 + f"\n{t}\n" + "=" * 70)

line("STEP 1 - LOAD documents")
docs = load_documents(config.DATA_DIR)
print(f"{len(docs)} documents loaded. Example: {docs[6].source}  title='{docs[6].title}'")

line("STEP 2 - CHUNK")
chunks = chunk_documents(docs, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
print(f"{len(chunks)} chunks in total")
ex = [c for c in chunks if c.source == "07_annual_leave.txt"]
for c in ex:
    print(f"\n--- chunk #{c.id} ({len(c.text.split())} words) ---\n{c.text}")

line("STEP 3 - EMBED every chunk and the question")
emb = Embedder(config.EMBED_MODEL)
M = emb.encode([c.text for c in chunks])
q = emb.encode([question])[0]
print(f"chunk matrix shape: {M.shape}   (one row of 384 numbers per chunk)")
print(f"question vector shape: {q.shape}")
print(f"question: {question!r}")
print(f"first 6 numbers of the question vector: {np.round(q[:6], 3)}")

line("STEP 4 - COSINE SIMILARITY (NumPy)")
dot = M @ q
norms = np.linalg.norm(M, axis=1) * np.linalg.norm(q)
scores = cosine_similarity(q, M)
best = int(np.argmax(scores))
print(f"For the best chunk (#{best}): dot={dot[best]:.3f}  |chunk|*|q|={norms[best]:.3f}  "
      f"cosine={dot[best]:.3f}/{norms[best]:.3f}={scores[best]:.3f}")
print(f"score range over all {len(scores)} chunks: min={scores.min():.3f} max={scores.max():.3f}")

line("STEP 5 - TOP-K")
idx = top_k(scores, config.TOP_K)
for rank, i in enumerate(idx, 1):
    keep = "kept" if scores[i] >= config.MIN_SCORE else "DROPPED (< MIN_SCORE)"
    print(f"rank {rank}: chunk #{i:2d} score={scores[i]:.3f}  {chunks[i].source}  [{keep}]")
worst = np.argsort(scores)[:3]
print("lowest 3 (ignored):", [(int(i), chunks[i].source, round(float(scores[i]), 3)) for i in worst])

line("STEP 6 - BUILD THE PROMPT")
contexts = [chunks[i].text for i in idx if scores[i] >= config.MIN_SCORE]
prompt = build_rag_prompt(question, contexts)
print("SYSTEM:\n" + RAG_SYSTEM + "\n\nUSER:\n" + prompt)

line("STEP 7 - LLM GENERATES THE ANSWER")
llm = LLM(config.LLM_MODEL, config.MAX_NEW_TOKENS)
tok = llm.tokenizer
text = tok.apply_chat_template([{"role": "system", "content": RAG_SYSTEM},
                               {"role": "user", "content": prompt}], tokenize=False,
                              add_generation_prompt=True)
n_tokens = len(tok(text)["input_ids"])
print(f"prompt length: {n_tokens} tokens")
print("\nANSWER WITH RAG:\n" + llm.chat(RAG_SYSTEM, prompt))
from rag.llm import NO_RAG_SYSTEM
print("\nANSWER WITHOUT RAG (same model, no context):\n" + llm.chat(NO_RAG_SYSTEM, question))
