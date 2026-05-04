"""LLM-as-judge rubric and deterministic fallback judge."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class JudgeResult:
    correctness: float
    groundedness: float
    business_value: float
    rationale: str


def judge_answer(
    question: str,
    answer: str,
    expected_answer: str,
    contexts: list[str],
) -> JudgeResult:
    """Score an answer using transparent lexical heuristics."""
    expected_terms = {term.lower() for term in expected_answer.split() if len(term) > 3}
    answer_terms = {term.lower().strip(".,;:") for term in answer.split()}
    overlap = len(expected_terms & answer_terms) / max(len(expected_terms), 1)
    groundedness = 1.0 if contexts else 0.0
    business_value = (
        1.0
        if any(word in answer.lower() for word in ["negocio", "impacto", "metrica"])
        else overlap
    )
    return JudgeResult(
        correctness=round(overlap, 3),
        groundedness=groundedness,
        business_value=round(business_value, 3),
        rationale=f"Pergunta avaliada: {question}",
    )
