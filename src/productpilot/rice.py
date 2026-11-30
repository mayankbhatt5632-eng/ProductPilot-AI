"""Transparent, deterministic RICE feature prioritisation."""

from __future__ import annotations

import pandas as pd

from src.productpilot.config import RAW_DATA_DIR, PROCESSED_DATA_DIR


def calculate_rice(features: pd.DataFrame) -> pd.DataFrame:
    """Calculate RICE = Reach × Impact × Confidence / Effort.

    Reach: users affected per quarter.
    Impact: relative impact score (1=low, 2=medium, 3=high).
    Confidence: percentage from 0 to 100.
    Effort: person-months; must be greater than zero.
    """
    required = {
        "feature_id", "feature_name", "reach_per_quarter",
        "impact", "confidence_pct", "effort_person_months"
    }
    missing = required - set(features.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    result = features.copy()
    if (result["effort_person_months"] <= 0).any():
        raise ValueError("Effort must be greater than zero.")
    if not result["confidence_pct"].between(0, 100).all():
        raise ValueError("Confidence must be between 0 and 100.")
    if (result["reach_per_quarter"] < 0).any():
        raise ValueError("Reach cannot be negative.")

    result["rice_score"] = (
        result["reach_per_quarter"]
        * result["impact"]
        * (result["confidence_pct"] / 100)
        / result["effort_person_months"]
    )
    result = result.sort_values(
        ["rice_score", "feature_id"], ascending=[False, True]
    ).reset_index(drop=True)
    result["priority_rank"] = result.index + 1
    return result


def main() -> None:
    features_path = RAW_DATA_DIR / "product_features.csv"
    features = pd.read_csv(features_path)
    ranked = calculate_rice(features)
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = PROCESSED_DATA_DIR / "rice_ranked_features.csv"
    ranked.to_csv(output_path, index=False)

    print("\nTop product opportunities:")
    print(ranked[["priority_rank", "feature_name", "rice_score"]].head(10).to_string(index=False))
    print(f"\nSaved ranking to: {output_path}")


if __name__ == "__main__":
    main()
