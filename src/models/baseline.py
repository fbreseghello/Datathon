"""Baseline model factory."""

from __future__ import annotations

from typing import Any

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def build_baseline(
    model_type: str = "logistic_regression",
    params: dict[str, Any] | None = None,
) -> Any:
    """Build a baseline classifier by name."""
    params = params or {}
    if model_type == "logistic_regression":
        return Pipeline(
            steps=[
                ("scaler", StandardScaler()),
                ("model", LogisticRegression(**params)),
            ]
        )
    if model_type == "dummy":
        return DummyClassifier(**params)
    raise ValueError(f"Unsupported baseline type: {model_type}")
