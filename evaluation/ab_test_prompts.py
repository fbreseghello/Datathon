"""Prompt A/B testing utilities."""

from __future__ import annotations

from collections.abc import Callable


def compare_prompts(
    questions: list[str],
    prompt_a: Callable[[str], str],
    prompt_b: Callable[[str], str],
    scorer: Callable[[str], float],
) -> dict[str, float | str]:
    """Compare two prompt functions with an injected scorer."""
    score_a = sum(scorer(prompt_a(question)) for question in questions) / max(len(questions), 1)
    score_b = sum(scorer(prompt_b(question)) for question in questions) / max(len(questions), 1)
    winner = "A" if score_a >= score_b else "B"
    return {"score_a": score_a, "score_b": score_b, "winner": winner}
