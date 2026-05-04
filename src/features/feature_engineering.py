"""Feature engineering pipeline with simple schema contracts."""

from __future__ import annotations

import argparse
import logging
import math
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def compute_features(df: pd.DataFrame, target_col: str = "target") -> pd.DataFrame:
    """Create deterministic features while preserving row count.

    Args:
        df: Input dataframe.
        target_col: Optional target column to preserve.

    Returns:
        Dataframe with engineered numeric features and optional target.
    """
    required = {"feature_1", "feature_2"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    result = pd.DataFrame(index=df.index)
    result["feature_1"] = pd.to_numeric(df["feature_1"], errors="coerce").fillna(0.0)
    result["feature_2"] = pd.to_numeric(df["feature_2"], errors="coerce").fillna(0.0)
    result["feature_1_x_feature_2"] = result["feature_1"] * result["feature_2"]
    result["feature_2_log1p"] = result["feature_2"].clip(lower=0).map(math.log1p)

    if "feature_cat" in df.columns:
        dummies = pd.get_dummies(df["feature_cat"].fillna("unknown"), prefix="feature_cat")
        result = pd.concat([result, dummies.astype(float)], axis=1)

    if target_col in df.columns:
        result[target_col] = df[target_col]

    if result.isna().any().any():
        raise ValueError("Feature pipeline produced null values")

    logger.info("Computed %d features for %d rows", len(result.columns), len(result))
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--target-col", default="target")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    features = compute_features(df, target_col=args.target_col)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    features.to_csv(output_path, index=False)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    main()
