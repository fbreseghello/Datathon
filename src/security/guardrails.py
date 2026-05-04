"""Input and output guardrails for the Datathon agent."""

from __future__ import annotations

import logging
import re
from typing import cast

logger = logging.getLogger(__name__)


class InputGuardrail:
    """Validate user input before sending it to an LLM."""

    INJECTION_PATTERNS = [
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"you\s+are\s+now\s+a",
        r"system:\s*",
        r"<\|im_start\|>",
        r"\[INST\]",
        r"forget\s+(everything|all|your\s+instructions)",
    ]

    def __init__(self, max_chars: int = 4096) -> None:
        self.max_chars = max_chars
        self._patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.INJECTION_PATTERNS]

    def validate(self, user_input: str) -> tuple[bool, str]:
        if len(user_input) > self.max_chars:
            return False, f"Input bloqueado: excede tamanho maximo ({self.max_chars} chars)."

        for pattern in self._patterns:
            if pattern.search(user_input):
                logger.warning("Prompt injection pattern detected")
                return False, "Input bloqueado: padrao suspeito detectado."

        return True, "OK"


class OutputGuardrail:
    """Sanitize model output before returning it to the user."""

    EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
    PHONE_RE = re.compile(r"(?<!\d)(?:\+?55\s?)?(?:\(?\d{2}\)?\s?)?\d{4,5}-?\d{4}(?!\d)")
    CPF_RE = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")

    def __init__(self, use_presidio: bool = False, language: str = "pt") -> None:
        self.language = language
        self.analyzer = None
        self.anonymizer = None
        if use_presidio:
            try:
                from presidio_analyzer import AnalyzerEngine
                from presidio_anonymizer import AnonymizerEngine
            except ImportError as exc:  # pragma: no cover
                raise RuntimeError("Install the security extra to enable Presidio") from exc
            self.analyzer = AnalyzerEngine()
            self.anonymizer = AnonymizerEngine()

    def sanitize(self, llm_output: str) -> str:
        if self.analyzer and self.anonymizer:  # pragma: no cover
            results = self.analyzer.analyze(
                text=llm_output,
                language=self.language,
                entities=["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "BR_CPF"],
            )
            if results:
                anonymized = self.anonymizer.anonymize(
                    text=llm_output,
                    analyzer_results=results,
                )
                return cast(str, anonymized.text)

        sanitized = self.EMAIL_RE.sub("[EMAIL]", llm_output)
        sanitized = self.PHONE_RE.sub("[PHONE]", sanitized)
        return self.CPF_RE.sub("[CPF]", sanitized)
