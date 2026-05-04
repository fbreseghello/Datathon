"""Training pipeline with standardized MLflow tracking."""

from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path
from typing import Any, cast

import pandas as pd
import yaml  # type: ignore[import-untyped]
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from src.models.baseline import build_baseline

logger = logging.getLogger(__name__)


def _safe_auc(y_true: Any, y_pred: Any) -> float:
    try:
        return float(roc_auc_score(y_true, y_pred))
    except ValueError:
        return 0.0


def train_model(
    df: pd.DataFrame,
    target_col: str,
    model_type: str,
    model_params: dict[str, Any],
    test_size: float = 0.2,
    random_state: int = 42,
) -> tuple[Any, dict[str, float]]:
    """Train baseline model and return artifact plus metrics."""
    if target_col not in df.columns:
        raise ValueError(f"Target column not found: {target_col}")

    X = df.drop(columns=[target_col])
    y = df[target_col]
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y if y.nunique() > 1 else None,
    )

    model = build_baseline(model_type, model_params)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    metrics = {
        "auc": _safe_auc(y_test, y_pred),
        "precision": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1": float(f1_score(y_test, y_pred, zero_division=0)),
    }
    return model, metrics


def train_and_log(df: pd.DataFrame, config: dict[str, Any]) -> str:
    """Train and log model in MLflow with required governance tags."""
    try:
        import mlflow
        import mlflow.sklearn
    except ImportError as exc:  # pragma: no cover - exercised in minimal envs
        raise RuntimeError("Install mlflow to use train_and_log") from exc

    target_col = config["target_col"]
    baseline_config = config.get("baseline", {})
    model_type = baseline_config.get("type", "logistic_regression")
    model_params = baseline_config.get("params", {})

    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "mlruns"))
    with mlflow.start_run(run_name=config["model_name"]) as run:
        mlflow.log_params(model_params)
        mlflow.log_param("test_size", config.get("test_size", 0.2))
        mlflow.log_param("random_state", config.get("random_state", 42))
        mlflow.log_param("n_rows", len(df))
        mlflow.log_param("n_features", len(df.columns) - 1)

        mlflow.set_tags(
            {
                "model_name": config["model_name"],
                "model_type": "classification",
                "training_data_version": config.get("training_data_version", "unknown"),
                "owner": config.get("owner", "grupo-XX"),
                "risk_level": config.get("risk_level", "medium"),
                "fairness_checked": "false",
                "git_sha": os.getenv("GIT_SHA", "local"),
                "phase": "datathon-fase05",
            }
        )

        model, metrics = train_model(
            df=df,
            target_col=target_col,
            model_type=model_type,
            model_params=model_params,
            test_size=config.get("test_size", 0.2),
            random_state=config.get("random_state", 42),
        )
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, "model")

        reports_path = Path("reports")
        reports_path.mkdir(exist_ok=True)
        (reports_path / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
        logger.info("Training completed: %s", metrics)
        return cast(str, run.info.run_id)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="configs/model_config.yaml")
    parser.add_argument("--data", default="data/processed/features.csv")
    args = parser.parse_args()

    config = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    df = pd.read_csv(args.data)
    run_id = train_and_log(df, config)
    print(run_id)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
