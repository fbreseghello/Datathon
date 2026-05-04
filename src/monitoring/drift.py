"""Drift detection with PSI and optional Evidently report."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import cast

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class DriftDecision:
    psi: float
    status: str
    retrain: bool


def population_stability_index(
    reference: pd.Series,
    current: pd.Series,
    buckets: int = 10,
    epsilon: float = 1e-6,
) -> float:
    """Compute PSI for one numeric feature."""
    ref = pd.to_numeric(reference, errors="coerce").dropna()
    cur = pd.to_numeric(current, errors="coerce").dropna()
    if ref.empty or cur.empty:
        return 0.0

    quantiles = np.linspace(0, 1, buckets + 1)
    edges = np.unique(np.quantile(ref, quantiles))
    if len(edges) < 2:
        return 0.0

    ref_counts, _ = np.histogram(ref, bins=edges)
    cur_counts, _ = np.histogram(cur, bins=edges)
    ref_pct = np.maximum(ref_counts / max(ref_counts.sum(), 1), epsilon)
    cur_pct = np.maximum(cur_counts / max(cur_counts.sum(), 1), epsilon)
    return float(np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct)))


def evaluate_psi(psi: float, warning: float = 0.1, retrain: float = 0.2) -> DriftDecision:
    """Map PSI to operational decision."""
    if psi >= retrain:
        return DriftDecision(psi=psi, status="retrain", retrain=True)
    if psi >= warning:
        return DriftDecision(psi=psi, status="warning", retrain=False)
    return DriftDecision(psi=psi, status="ok", retrain=False)


def evidently_report(reference_data: pd.DataFrame, current_data: pd.DataFrame) -> dict[str, object]:
    """Run Evidently drift report when installed."""
    try:
        from evidently.metric_preset import DataDriftPreset
        from evidently.report import Report
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("Install the monitoring extra to enable Evidently") from exc

    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference_data, current_data=current_data)
    return cast(dict[str, object], report.as_dict())
