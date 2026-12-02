# Haqqi (حقي) – an Egyptian Labour Law helper (RAG chatbot)

**Course:** AIE417 – Selected Topics in AI 1 · Assignment 2

## 1. The idea

**The problem.** Egypt's new Labour Law, **Law No. 14 of 2025**, came into force on **1 September 2025** and replaced Law No. 12 of 2003. Many workers don't know what changed: maternity leave, notice periods, the annual raise, pre-signed resignations, the new labour courts. They also can't afford a lawyer for simple questions. General-purpose chatbots answer from outdated or invented knowledge, often citing the old law or laws that don't exist.

**The solution.** Haqqi ("my right") is a chatbot that answers labour-law questions in plain language. It grounds every answer in a curated knowledge base and shows the sources it used.

**Target users.**
- Private-sector employees, including people who want to check a job offer.
- Small business owners and HR staff who need quick compliance answers.
- Students and NGOs that do workers' rights awareness.

> Haqqi gives general information, not legal advice. See the disclaimer in section 6.

## 2. Knowledge base (`data/`)

The knowledge base has **25 documents** of about 6,400 words, one per topic. I wrote them as educational summaries of the law, based on public summaries of Law No. 14 of 2025 by EY, Clyde & Co, Lockton, Deloitte and others:

| # | Topic | # | Topic |
|---|---|---|---|
| 01 | Overview of Law 14/2025 | 14 | Minimum wage |
| 02 | Scope & definitions | 15 | Termination by employer |
| 03 | Employment contract | 16 | Resignation & notice |
| 04 | Probation | 17 | End-of-service compensation |
| 05 | Working hours & rest | 18 | Discipline & penalties |
| 06 | Overtime & holiday work | 19 | Women workers |
| 07 | Annual leave | 20 | Child labour |
| 08 | Sick leave | 21 | Occupational safety |
| 09 | Maternity & childcare | 22 | Disputes & labour courts |
| 10 | Paternity & family leave | 23 | Remote / flexible work |
| 11 | Hajj, exam & unpaid leave | 24 | Social insurance basics |
| 12 | Wages & deductions | 25 | Practical FAQ |
| 13 | Annual periodic raise | | |

The loader also accepts `.pdf` and `.md` files. To add a document, drop it into `data/` and the index rebuilds automatically.

## 3. Implementation

```
question ─► embed (MiniLM) ─► cosine similarity vs. 74 chunk vectors (NumPy) ─► Top-K chunks
        ─► prompt = system rules + numbered context + question ─► Qwen2.5-1.5B-Instruct ─► answer + sources
```

| Step | File | What it does |
|---|---|---|
| Loading | `rag/loader.py` | Reads `.txt`/`.md`/`.pdf` files and takes the title from the first `Title:` line. |
| Chunking | `rag/chunker.py` | Sentence-aware chunks of at most **120 words** with **~30 words of overlap**. The document title is prepended to each chunk so it keeps its context. The 25 documents become **74 chunks**. |
| Embeddings | `rag/embedder.py` | `sentence-transformers/all-MiniLM-L6-v2` turns text into 384-dimensional vectors. They are cached in `index/index.npz`. |
| Similarity + Top-K | `rag/retriever.py` | **Pure NumPy:** `cos = (M·q) / (‖M‖·‖q‖)`, then `np.argpartition` for O(n) top-k selection and a sort of only the k winners. Chunks scoring below 0.25 are dropped; if nothing is left, the bot says it doesn't know. |
| LLM | `rag/llm.py` | **`Qwen/Qwen2.5-1.5B-Instruct`** from Hugging Face runs locally on CPU with `transformers`, using greedy decoding. The RAG system prompt tells the model to answer **only from the context**, to copy numbers exactly, and to answer in Arabic when asked in Arabic. |
| Pipeline | `rag/pipeline.py` | Ties the steps together: `answer_with_rag()` and `answer_without_rag()`. |
| UI | `app.py` | Streamlit chat with three modes (RAG, no RAG, compare both), a Top-K slider, the retrieved chunks with their similarity scores, the cited sources and example questions. |
| Evaluation | `evaluate.py`, `eval/questions.json` | See section 4. |

All settings (chunk size, K, model names) are in `rag/config.py`. You can switch the model with an environment variable, for example `LLM_MODEL=Qwen/Qwen2.5-0.5B-Instruct` for a faster model.

## 4. Evaluation

**Method.** The test set has **14 questions**. Each one is answered **with RAG** and **without RAG** by the same LLM. Three metrics are measured:
- **Retrieval Hit@4:** is a document that contains the answer among the top 4 chunks?
- **MRR:** 1 divided by the rank of the first correct chunk.
- **Correctness:** the fraction of required key facts that appear in the answer, such as "30 days" or "3%". Each fact lists acceptable phrasings.

Every answer was also read by hand. One RAG answer said "regular wage plus double" instead of "three times", so I added that equivalent phrasing to `questions.json` and rescored with `python evaluate.py --rescore`.

**Results** (CPU, 4 cores). Full answers are in [`eval/results.md`](eval/results.md).

| Metric | With RAG | Without RAG |
|---|---|---|
| Correctness (key facts) | **100%** (14/14) | 18% |
| Retrieval Hit@4 | 100% | – |
| Retrieval MRR | 1.00 | – |
| Avg. time per answer | 11.4 s | 8.5 s |

**Examples of what the LLM says without RAG:**

| Question | Without RAG (wrong) | With RAG (correct) |
|---|---|---|
| Annual leave after 10 years? | "25 days … regulated by Labour Law No. 78 of 1994" (no such labour law) | 30 days |
| Maternity leave length? | "up to 12 months of unpaid maternity leave" | 4 months (120 days), fully paid |
| How many times? | "90 days … taken once" (wrong even for the old law) | Up to 3 times |

**Findings.**
1. **RAG removes hallucinations.** Without context, the 1.5B model invents law numbers and figures, or repeats the old 2003 rules. With retrieval it answered all 14 questions correctly and cited its sources.
2. **Retrieval is the strong part.** Each document covers one topic and carries its title in every chunk, so the right document ranked first for every question. Only a few questions need several documents. For example, maternity facts appear in documents 01, 09 and 19, so all three count as correct.
3. **Cost.** RAG adds about 3 seconds per answer because the prompt is longer. Retrieval itself takes milliseconds.
4. **Limitations.**
   - A small model sometimes rephrases numbers ("wage plus double"), so keyword scoring needs a human check.
   - Questions that need facts from several documents depend on the right chunks fitting in the top K.
   - The bot is only as current as its documents.

## 5. How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py          # chat UI at http://localhost:8501
python evaluate.py            # re-run the evaluation (~5 min on CPU)
```

The first run downloads about 3 GB of models from Hugging Face. The app needs about 8 GB of RAM. On a slow laptop, use `LLM_MODEL=Qwen/Qwen2.5-0.5B-Instruct streamlit run app.py`.

## 6. Disclaimer about the data

I wrote the knowledge base from public secondary summaries of Law No. 14 of 2025, not from the official Arabic gazette text. Some details differ between sources or were carried over from the 2003 law where summaries were silent; the documents flag these. Examples are the exact paternity-leave length, the compensation formula and the sick-pay percentages. Before real-world use, check the figures against the official law text, and update the minimum wage whenever the National Council for Wages changes it.
