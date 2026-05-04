"""RAGAS evaluation adapter with deterministic fallback metrics."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from src.agent.rag_pipeline import cosine_score


def evaluate_rag_pipeline(
    golden_set_path: str,
    rag_fn: Callable[[str], tuple[str, list[str]]],
    use_ragas: bool = False,
) -> dict[str, float]:
    """Evaluate a RAG pipeline on the golden set."""
    golden_set = json.loads(Path(golden_set_path).read_text(encoding="utf-8"))

    if use_ragas:
        try:
            from datasets import Dataset
            from ragas import evaluate
            from ragas.metrics import (
                answer_relevancy,
                context_precision,
                context_recall,
                faithfulness,
            )
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError("Install the llm extra to enable RAGAS") from exc

        rows = []
        for item in golden_set:
            answer, contexts = rag_fn(item["query"])
            rows.append(
                {
                    "question": item["query"],
                    "answer": answer,
                    "contexts": contexts,
                    "ground_truth": item["expected_answer"],
                }
            )
        scores = evaluate(
            Dataset.from_list(rows),
            metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
        )
        return {metric: float(scores[metric]) for metric in scores}

    similarities = []
    context_hits = []
    for item in golden_set:
        answer, contexts = rag_fn(item["query"])
        similarities.append(cosine_score(answer, item["expected_answer"]))
        expected_contexts = set(item.get("contexts", []))
        context_hits.append(float(bool(expected_contexts.intersection(contexts))))

    avg_answer = sum(similarities) / len(similarities)
    avg_context = sum(context_hits) / len(context_hits)
    return {
        "faithfulness": avg_context,
        "answer_relevancy": avg_answer,
        "context_precision": avg_context,
        "context_recall": avg_context,
    }
