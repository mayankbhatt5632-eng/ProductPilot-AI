"""Load ProductPilot datasets into PostgreSQL."""

from pathlib import Path

import pandas as pd
from sqlalchemy import text

from src.productpilot.database import get_engine


DATA_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

# Parent tables must load before dependent tables.
DATASETS = {
    "customers": {
        "file": "customers.csv",
        "directory": DATA_DIR,
        "dates": ["signup_date"],
    },
    "product_features": {
        "file": "product_features.csv",
        "directory": DATA_DIR,
        "dates": [],
    },
    "feature_requests": {
        "file": "feature_requests_mapped.csv",
        "directory": PROCESSED_DIR,
        "dates": ["submitted_at"],
    },
    "product_events": {
        "file": "product_events.csv",
        "directory": DATA_DIR,
        "dates": ["event_timestamp"],
    },
    "reviews": {
        "file": "reviews.csv",
        "directory": DATA_DIR,
        "dates": ["review_date"],
    },
    "support_tickets": {
        "file": "support_tickets.csv",
        "directory": DATA_DIR,
        "dates": ["created_at"],
    },
}


def load_dataset(connection, table_name, config):
    """Read, transform and insert one dataset."""

    file_path = config["directory"] / config["file"]

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    df = pd.read_csv(file_path)

    # Convert date columns to Python date/datetime objects.
    for column in config["dates"]:
        parsed = pd.to_datetime(df[column], errors="raise")

        if table_name in {"customers", "reviews", "support_tickets"}:
            df[column] = parsed.dt.date
        else:
            df[column] = parsed.dt.to_pydatetime()

    # Insert records in manageable batches.
    df.to_sql(
        name=table_name,
        con=connection,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi",
    )

    return len(df)


def run_ingestion():
    """Load all datasets in one database transaction."""

    engine = get_engine()
    total_records = 0

    try:
        with engine.begin() as connection:

            print("\nPRODUCTPILOT DATA INGESTION")
            print("=" * 50)

            for table_name, config in DATASETS.items():
                count = load_dataset(
                    connection,
                    table_name,
                    config,
                )

                total_records += count

                print(
                    f"{table_name:<22} "
                    f"{count:>8,} records loaded"
                )

            print("-" * 50)
            print(f"TOTAL: {total_records:,} records loaded")

        print("\nTransaction committed successfully.")

    except Exception:
        print("\nIngestion failed. Transaction rolled back.")
        raise

    finally:
        engine.dispose()


if __name__ == "__main__":
    run_ingestion()