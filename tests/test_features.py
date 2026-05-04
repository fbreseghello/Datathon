"""Tests for feature engineering contracts."""

from __future__ import annotations

from src.features.feature_engineering import compute_features


def test_no_nulls(sample_data):
    result = compute_features(sample_data)
    assert result.isnull().sum().sum() == 0


def test_row_count_preserved(sample_data):
    result = compute_features(sample_data)
    assert len(result) == len(sample_data)


def test_expected_features_created(sample_data):
    result = compute_features(sample_data)
    assert "feature_1_x_feature_2" in result.columns
    assert "feature_2_log1p" in result.columns
