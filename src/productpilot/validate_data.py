
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

datasets = {
    "customers": "customers.csv",
    "feature_requests": "feature_requests.csv",
    "product_events": "product_events.csv",
    "product_features": "product_features.csv",
    "reviews": "reviews.csv",
    "support_tickets": "support_tickets.csv",
}

data = {
    name: pd.read_csv(DATA_DIR / filename)
    for name, filename in datasets.items()
}

print("\nPRODUCTPILOT AI - DATA QUALITY REPORT")
print("=" * 55)

# 1. Record counts
for name, df in data.items():
    print(f"{name}: {len(df):,} records")

# 2. Primary key validation
primary_keys = {
    "customers": "customer_id",
    "feature_requests": "request_id",
    "product_events": "event_id",
    "product_features": "feature_id",
    "reviews": "review_id",
    "support_tickets": "ticket_id",
}

print("\nPRIMARY KEY VALIDATION")

for name, key in primary_keys.items():
    df = data[name]
    duplicates = df[key].duplicated().sum()
    missing = df[key].isna().sum()

    print(
        f"{name}: duplicates={duplicates}, "
        f"missing_keys={missing}"
    )

# 3. Foreign key validation
customer_ids = set(data["customers"]["customer_id"])
feature_ids = set(data["product_features"]["feature_id"])

print("\nFOREIGN KEY VALIDATION")

for name in [
    "feature_requests",
    "product_events",
    "reviews",
    "support_tickets",
]:
    invalid = (
        ~data[name]["customer_id"].isin(customer_ids)
    ).sum()

    print(f"{name}: invalid customer references={invalid}")

# Validate requested features against product feature names
feature_names = set(data["product_features"]["feature_name"])

invalid_features = (
    ~data["feature_requests"]["requested_feature"].isin(feature_names)
).sum()

print(
    f"feature_requests: invalid feature references="
    f"{invalid_features}"
)

# 4. Missing values
print("\nMISSING VALUE VALIDATION")

for name, df in data.items():
    print(f"\n{name}")
    print(df.isnull().sum().to_string())

# 5. Business rule validation
print("\nBUSINESS RULE VALIDATION")

reviews = data["reviews"]
features = data["product_features"]

print(
    "Invalid ratings:",
    (~reviews["rating"].between(1, 5)).sum()
)

print(
    "Invalid confidence:",
    (~features["confidence_pct"].between(0, 100)).sum()
)

print(
    "Invalid effort:",
    (features["effort_person_months"] <= 0).sum()
)

# 6. Date validation
date_columns = {
    "customers": ["signup_date"],
    "feature_requests": ["submitted_at"],
    "product_events": ["event_timestamp"],
    "reviews": ["review_date"],
    "support_tickets": ["created_at"],
}

print("\nDATE VALIDATION")

for name, columns in date_columns.items():
    for column in columns:
        parsed = pd.to_datetime(
            data[name][column],
            errors="coerce"
        )

        invalid = parsed.isna().sum()
        print(f"{name}.{column}: invalid dates={invalid}")

print("\nDATA QUALITY INSPECTION COMPLETED")
