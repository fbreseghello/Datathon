"""Monitoring tests."""

from __future__ import annotations

import pandas as pd

from src.monitoring.drift import evaluate_psi, population_stability_index


def test_psi_decision_retrain():
    decision = evaluate_psi(0.25)
    assert decision.retrain
    assert decision.status == "retrain"


def test_psi_is_non_negative():
    psi = population_stability_index(pd.Series([1, 2, 3, 4]), pd.Series([1, 2, 4, 5]))
    assert psi >= 0
