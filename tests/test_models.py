"""Tests for baseline training."""

from __future__ import annotations

from src.features.feature_engineering import compute_features
from src.models.train import train_model


def test_train_model_returns_metrics(sample_data):
    features = compute_features(sample_data)
    _, metrics = train_model(
        df=features,
        target_col="target",
        model_type="logistic_regression",
        model_params={"max_iter": 200},
        test_size=0.3,
    )
    assert {"auc", "precision", "recall", "f1"} <= set(metrics)
