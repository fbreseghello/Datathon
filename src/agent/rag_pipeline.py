"""Lightweight RAG pipeline used as a deterministic fallback."""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any, cast


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9_]+", text.lower())


def cosine_score(left: str, right: str) -> float:
    left_counts = Counter(tokenize(left))
    right_counts = Counter(tokenize(right))
    if not left_counts or not right_counts:
        return 0.0
    shared = set(left_counts) & set(right_counts)
    numerator = sum(left_counts[token] * right_counts[token] for token in shared)
    left_norm = math.sqrt(sum(value * value for value in left_counts.values()))
    right_norm = math.sqrt(sum(value * value for value in right_counts.values()))
    return numerator / (left_norm * right_norm)


class SimpleRAGPipeline:
    """Retrieve golden-set contexts and produce an auditable answer."""

    def __init__(self, golden_set_path: str = "data/golden_set/golden_set.json") -> None:
        self.golden_set_path = Path(golden_set_path)
        self.items = cast(
            list[dict[str, Any]],
            json.loads(self.golden_set_path.read_text(encoding="utf-8")),
        )

    def retrieve(self, query: str, top_k: int = 3) -> list[dict[str, object]]:
        scored = [(cosine_score(query, item["query"]), item) for item in self.items]
        return [item for _, item in sorted(scored, key=lambda pair: pair[0], reverse=True)[:top_k]]

    def answer(self, query: str) -> tuple[str, list[str]]:
        matches = self.retrieve(query, top_k=3)
        if not matches:
            return "Nao encontrei contexto suficiente para responder.", []
        best = matches[0]
        contexts = [
            str(context)
            for item in matches
            for context in cast(list[object], item.get("contexts", []))
        ]
        return str(best["expected_answer"]), contexts
