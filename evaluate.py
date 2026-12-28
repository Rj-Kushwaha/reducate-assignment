import csv
import time
import tracemalloc

import ollama

from rag import load_document, retrieve

MODEL = "qwen2.5:1.5b"
PDF_PATH = "document.pdf"
CSV_PATH = "questions.csv"
RESULTS_PATH = "evaluation_results.csv"


def evaluate():
    chunks = load_document(PDF_PATH)
    with open(CSV_PATH, newline="", encoding="utf-8") as source:
        questions = list(csv.DictReader(source))

    results = []
    for item in questions:
        context_chunks = retrieve(chunks, item["question"])
        context = "\n\n".join(
            f"[Page {chunk['page']}]\n{chunk['text']}" for chunk in context_chunks
        )
        prompt = (
            "Answer only from the supplied text. "
            "If unsupported, say 'Not found in document.'\n\n"
            f"{context}\n\nQuestion: {item['question']}"
        )

        tracemalloc.start()
        start = time.perf_counter()
        try:
            response = ollama.chat(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                options={"temperature": 0},
            )
            answer = response["message"]["content"].strip()
            error = ""
        except Exception as exc:
            answer = ""
            error = str(exc)
        elapsed = time.perf_counter() - start
        _, peak_memory = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        results.append({
            "question": item["question"],
            "difficulty": item["difficulty"],
            "expected_answer": item["expected_answer"],
            "page": item["page"],
            "actual_answer": answer,
            "human_mark": "",
            "time_seconds": round(elapsed, 4),
            "peak_memory_bytes": peak_memory,
            "error": error,
        })

    with open(RESULTS_PATH, "w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"Wrote {len(results)} answers to {RESULTS_PATH}")


if __name__ == "__main__":
    evaluate()
