
"""ProductPilot AI - Product Analytics Engine."""

import pandas as pd
from sqlalchemy import text

from src.productpilot.database import get_engine


# ==========================================
# DATABASE TABLE LOADER
# ==========================================

def load_table(table_name):
    """Load a PostgreSQL table into a Pandas DataFrame."""

    allowed_tables = [
        "customers",
        "product_features",
        "feature_requests",
        "product_events",
        "reviews",
        "support_tickets",
    ]

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    engine = get_engine()

    try:
        with engine.connect() as connection:
            df = pd.read_sql(
                text(f"SELECT * FROM {table_name}"),
                connection
            )
        return df

    finally:
        engine.dispose()


# ==========================================
# 1. CUSTOMER ANALYTICS
# ==========================================

def customer_analytics():

    customers = load_table("customers")

    print("\nCUSTOMER ANALYTICS")
    print("=" * 45)

    # 1. Total customers
    print("\n1. TOTAL CUSTOMERS")
    print("Total:", len(customers))

    # 2. Customers by country
    print("\n2. CUSTOMERS BY COUNTRY")
    print(customers["country"].value_counts().to_string())

    # 3. Customers by device
    print("\n3. CUSTOMERS BY DEVICE")
    print(customers["device_type"].value_counts().to_string())

    # 4. Acquisition channels
    print("\n4. ACQUISITION CHANNELS")
    print(
        customers["acquisition_channel"]
        .value_counts()
        .to_string()
    )

    # 5. Monthly signups
    print("\n5. MONTHLY CUSTOMER SIGNUPS")

    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"]
    )

    monthly_signups = (
        customers
        .groupby(customers["signup_date"].dt.to_period("M"))
        .size()
    )

    print(monthly_signups.to_string())

    print("\nCUSTOMER ANALYTICS COMPLETED")


# ==========================================
# 2. PRODUCT EVENT ANALYTICS
# ==========================================

def product_event_analytics():

    events = load_table("product_events")

    print("\nPRODUCT EVENT ANALYTICS")
    print("=" * 45)

    # 1. Total events
    print("\n1. TOTAL PRODUCT EVENTS")
    print("Total:", len(events))

    # 2. Event type distribution
    print("\n2. EVENT TYPE DISTRIBUTION")
    print(events["event_type"].value_counts().to_string())

    # 3. Events by device
    print("\n3. EVENTS BY DEVICE")
    print(events["device_type"].value_counts().to_string())

    # 4. Unique active customers
    print("\n4. UNIQUE ACTIVE CUSTOMERS")
    print(events["customer_id"].nunique())

    # 5. Total sessions
    print("\n5. TOTAL SESSIONS")
    print(events["session_id"].nunique())

    print("\nPRODUCT EVENT ANALYTICS COMPLETED")


# ==========================================
# 3. FEATURE REQUEST ANALYTICS
# ==========================================

def feature_request_analytics():

    requests = load_table("feature_requests")

    print("\nFEATURE REQUEST ANALYTICS")
    print("=" * 45)

    # 1. Total requests
    print("\n1. TOTAL FEATURE REQUESTS")
    print("Total:", len(requests))

    # 2. Most requested features
    print("\n2. MOST REQUESTED FEATURES")
    print(
        requests["requested_feature"]
        .value_counts()
        .head(10)
        .to_string()
    )

    # 3. Customer problem themes
    print("\n3. CUSTOMER PROBLEM THEMES")
    print(requests["problem_theme"].value_counts().to_string())

    # 4. Unique customers
    print("\n4. UNIQUE CUSTOMERS")
    print(requests["customer_id"].nunique())

    # 5. Monthly requests
    print("\n5. MONTHLY FEATURE REQUESTS")

    requests["submitted_at"] = pd.to_datetime(
        requests["submitted_at"]
    )

    monthly_requests = (
        requests
        .groupby(requests["submitted_at"].dt.to_period("M"))
        .size()
    )

    print(monthly_requests.to_string())

    print("\nFEATURE REQUEST ANALYTICS COMPLETED")


# ==========================================
# 4. CUSTOMER REVIEW ANALYTICS
# ==========================================

def review_analytics():

    reviews = load_table("reviews")

    print("\nCUSTOMER REVIEW ANALYTICS")
    print("=" * 45)

    # 1. Total reviews
    print("\n1. TOTAL REVIEWS")
    print("Total:", len(reviews))

    # 2. Average rating
    print("\n2. AVERAGE CUSTOMER RATING")
    print(round(reviews["rating"].mean(), 2), "/ 5")

    # 3. Rating distribution
    print("\n3. RATING DISTRIBUTION")
    print(
        reviews["rating"]
        .value_counts()
        .sort_index()
        .to_string()
    )

    # 4. Sentiment distribution
    print("\n4. SENTIMENT DISTRIBUTION")
    print(reviews["sentiment_label"].value_counts().to_string())

    # 5. Review themes
    print("\n5. REVIEW THEMES")
    print(reviews["theme_seed"].value_counts().to_string())

    # 6. Average rating by sentiment
    print("\n6. RATING BY SENTIMENT")
    print(
        reviews.groupby("sentiment_label")["rating"]
        .mean()
        .round(2)
        .to_string()
    )

    print("\nCUSTOMER REVIEW ANALYTICS COMPLETED")



# ==========================================
# 5. SUPPORT TICKET ANALYTICS
# ==========================================

def support_ticket_analytics():

    tickets = load_table("support_tickets")

    print("\nSUPPORT TICKET ANALYTICS")
    print("=" * 45)

    # 1. Total support tickets
    print("\n1. TOTAL SUPPORT TICKETS")
    print("Total:", len(tickets))

    # 2. Priority distribution
    print("\n2. TICKETS BY PRIORITY")
    print(
        tickets["priority"]
        .value_counts()
        .to_string()
    )

    # 3. Ticket status distribution
    print("\n3. TICKETS BY STATUS")
    print(
        tickets["status"]
        .value_counts()
        .to_string()
    )

    # 4. Customer problem themes
    print("\n4. CUSTOMER PROBLEM THEMES")
    print(
        tickets["theme_seed"]
        .value_counts()
        .to_string()
    )

    # 5. Monthly ticket volume
    print("\n5. MONTHLY SUPPORT TICKETS")

    tickets["created_at"] = pd.to_datetime(
        tickets["created_at"]
    )

    monthly_tickets = (
        tickets
        .groupby(
            tickets["created_at"].dt.to_period("M")
        )
        .size()
    )

    print(monthly_tickets.to_string())

    # 6. Priority versus status
    print("\n6. PRIORITY VS STATUS")
    print(
        pd.crosstab(
            tickets["priority"],
            tickets["status"]
        ).to_string()
    )

    print("\nSUPPORT TICKET ANALYTICS COMPLETED")
# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    tables = [
        "customers",
        "product_features",
        "feature_requests",
        "product_events",
        "reviews",
        "support_tickets",
    ]

    print("\nPRODUCTPILOT ANALYTICS ENGINE")
    print("=" * 45)

    # Verify that all database tables are accessible
    for table in tables:
        df = load_table(table)
        print(f"{table}: {len(df):,} records loaded")

    print("=" * 45)
    print("ALL TABLES LOADED SUCCESSFULLY!")

    # Execute all analytics modules
    customer_analytics()
    product_event_analytics()
    feature_request_analytics()
    review_analytics()
    support_ticket_analytics()

    print("\n" + "=" * 45)
    print("PRODUCTPILOT ANALYTICS ENGINE COMPLETED!")
