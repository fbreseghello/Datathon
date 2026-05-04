"""PII helpers used by docs, tests and guardrails."""

from __future__ import annotations

from src.security.guardrails import OutputGuardrail


def anonymize_text(text: str) -> str:
    """Anonymize common Brazilian PII patterns."""
    return OutputGuardrail().sanitize(text)
