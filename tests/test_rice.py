import pandas as pd
import pytest

from src.productpilot.rice import calculate_rice


def sample_features():
    return pd.DataFrame([
        {
            "feature_id": "F1", "feature_name": "Feature A",
            "reach_per_quarter": 1000, "impact": 2,
            "confidence_pct": 80, "effort_person_months": 4,
        },
        {
            "feature_id": "F2", "feature_name": "Feature B",
            "reach_per_quarter": 500, "impact": 3,
            "confidence_pct": 90, "effort_person_months": 3,
        },
    ])


def test_rice_formula_and_order():
    ranked = calculate_rice(sample_features())
    assert ranked.iloc[0]["feature_id"] == "F2"
    assert ranked.iloc[0]["rice_score"] == pytest.approx(450.0)
    assert ranked.iloc[1]["rice_score"] == pytest.approx(400.0)


def test_effort_must_be_positive():
    data = sample_features()
    data.loc[0, "effort_person_months"] = 0
    with pytest.raises(ValueError):
        calculate_rice(data)


def test_confidence_must_be_valid_percentage():
    data = sample_features()
    data.loc[0, "confidence_pct"] = 120
    with pytest.raises(ValueError):
        calculate_rice(data)
