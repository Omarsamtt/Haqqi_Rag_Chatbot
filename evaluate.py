"""Evaluation: run every test question through the chatbot WITH and WITHOUT RAG.

Metrics
- Retrieval Hit@K: is the document that contains the answer among the top-K chunks?
- Retrieval MRR:   1 / rank of the first chunk from the correct document.
- Correctness:     fraction of required key facts found in the answer (each fact has
                   a list of acceptable phrasings, matched case-insensitively).
                   Score 1.0 = fully correct, 0 = wrong / missing.
Writes eval/results.json and eval/results.md.

Run:  python evaluate.py            (generate answers + score)
      python evaluate.py --rescore  (re-score saved answers after editing questions.json)
"""
import json
import sys
import time
from pathlib import Path

from rag import config
from rag.pipeline import RAGPipeline

EVAL_DIR = Path(__file__).parent / "eval"


def fact_score(answer: str, facts: list[list[str]]) -> float:
    a = answer.lower().replace(" ", " ")
    return sum(any(alt.lower() in a for alt in alts) for alts in facts) / len(facts)


def summarize(rows):
    n = len(rows)
    return {
        "llm": config.LLM_MODEL, "embedder": config.EMBED_MODEL, "top_k": config.TOP_K,
        "n_questions": n,
        "hit_at_k": sum(r["hit"] for r in rows) / n,
        "mrr": sum(r["rr"] for r in rows) / n,
        "rag_correctness": sum(r["rag_score"] for r in rows) / n,
        "no_rag_correctness": sum(r["no_rag_score"] for r in rows) / n,
        "rag_avg_seconds": sum(r["rag_seconds"] for r in rows) / n,
        "no_rag_avg_seconds": sum(r["no_rag_seconds"] for r in rows) / n,
    }


def save(rows):
    summary = summarize(rows)
    (EVAL_DIR / "results.json").write_text(json.dumps({"summary": summary, "rows": rows},
                                                      indent=2, ensure_ascii=False))
    write_markdown(summary, rows)
    print(json.dumps(summary, indent=2))


def rescore():
    questions = json.loads((EVAL_DIR / "questions.json").read_text())
    rows = json.loads((EVAL_DIR / "results.json").read_text())["rows"]
    for item, row in zip(questions, rows):
        row["rag_score"] = fact_score(row["rag_answer"], item["facts"])
        row["no_rag_score"] = fact_score(row["no_rag_answer"], item["facts"])
    save(rows)


def main():
    questions = json.loads((EVAL_DIR / "questions.json").read_text())
    pipe = RAGPipeline()
    rows = []
    for i, item in enumerate(questions, 1):
        t0 = time.time()
        rag_ans, hits = pipe.answer_with_rag(item["q"])
        t_rag = time.time() - t0
        t0 = time.time()
        plain_ans = pipe.answer_without_rag(item["q"])
        t_plain = time.time() - t0

        sources = [h.chunk.source for h in hits]
        rank = next((r for r, s in enumerate(sources, 1) if s in item["sources"]), None)
        row = {
            "question": item["q"],
            "expected_sources": item["sources"],
            "retrieved": [{"source": h.chunk.source, "score": round(h.score, 3)} for h in hits],
            "hit": rank is not None,
            "rr": 1 / rank if rank else 0.0,
            "rag_answer": rag_ans,
            "rag_score": fact_score(rag_ans, item["facts"]),
            "rag_seconds": round(t_rag, 1),
            "no_rag_answer": plain_ans,
            "no_rag_score": fact_score(plain_ans, item["facts"]),
            "no_rag_seconds": round(t_plain, 1),
        }
        rows.append(row)
        print(f"[{i}/{len(questions)}] hit={row['hit']} rag={row['rag_score']:.2f} "
              f"no_rag={row['no_rag_score']:.2f}  {item['q']}", flush=True)

    save(rows)


def write_markdown(s, rows):
    md = ["# Evaluation results", "",
          f"LLM: `{s['llm']}` · Embeddings: `{s['embedder']}` · Top-K: {s['top_k']} · "
          f"Questions: {s['n_questions']}", "",
          "| Metric | With RAG | Without RAG |", "|---|---|---|",
          f"| Correctness (key facts) | **{s['rag_correctness']:.0%}** | {s['no_rag_correctness']:.0%} |",
          f"| Avg. time per answer (CPU) | {s['rag_avg_seconds']:.1f}s | {s['no_rag_avg_seconds']:.1f}s |",
          f"| Retrieval Hit@{s['top_k']} | {s['hit_at_k']:.0%} | n/a |",
          f"| Retrieval MRR | {s['mrr']:.2f} | n/a |", "",
          "## Per-question summary", "",
          "| # | Question | Correct doc retrieved (rank) | RAG score | No-RAG score |",
          "|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        rank = f"yes ({round(1 / r['rr'])})" if r["hit"] else "no"
        md.append(f"| {i} | {r['question']} | {rank} | {r['rag_score']:.2f} | {r['no_rag_score']:.2f} |")
    md += ["", "## Full answers", ""]
    for i, r in enumerate(rows, 1):
        top = ", ".join(f"{x['source']} ({x['score']})" for x in r["retrieved"])
        md += [f"### {i}. {r['question']}", "",
               f"*Retrieved:* {top}", "",
               f"**With RAG** (score {r['rag_score']:.2f}):", "", "> " + r["rag_answer"].replace("\n", "\n> "), "",
               f"**Without RAG** (score {r['no_rag_score']:.2f}):", "", "> " + r["no_rag_answer"].replace("\n", "\n> "), ""]
    (EVAL_DIR / "results.md").write_text("\n".join(md), encoding="utf-8")


if __name__ == "__main__":
    rescore() if "--rescore" in sys.argv else main()
