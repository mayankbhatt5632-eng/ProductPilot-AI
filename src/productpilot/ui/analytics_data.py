import streamlit as st
import pandas as pd

from src.productpilot.analytics import load_table


@st.cache_data(ttl=300)
def get_analytics_data(table_name):
    return load_table(table_name)


def get_overview_metrics():
    return {
        "customers": len(get_analytics_data("customers")),
        "events": len(get_analytics_data("product_events")),
        "reviews": len(get_analytics_data("reviews")),
        "tickets": len(get_analytics_data("support_tickets")),
    }


def get_customer_analytics():
    customers = get_analytics_data("customers").copy()
    customers["signup_date"] = pd.to_datetime(customers["signup_date"])

    monthly_signups = (
        customers.assign(month=customers["signup_date"].dt.strftime("%Y-%m"))
        .groupby("month")
        .size()
        .reset_index(name="signups")
    )

    return {
        "total_customers": len(customers),
        "country_distribution": customers["country"].value_counts(),
        "device_distribution": customers["device_type"].value_counts(),
        "acquisition_distribution": customers["acquisition_channel"].value_counts(),
        "monthly_signups": monthly_signups,
    }


def get_event_analytics():
    events = get_analytics_data("product_events")

    return {
        "total_events": len(events),
        "event_distribution": events["event_type"].value_counts(),
        "device_distribution": events["device_type"].value_counts(),
        "active_customers": events["customer_id"].nunique(),
        "total_sessions": events["session_id"].nunique(),
    }


def get_feature_request_analytics():
    requests = get_analytics_data("feature_requests").copy()
    requests["submitted_at"] = pd.to_datetime(requests["submitted_at"])

    monthly_requests = (
        requests.assign(month=requests["submitted_at"].dt.strftime("%Y-%m"))
        .groupby("month")
        .size()
        .reset_index(name="requests")
    )

    return {
        "total_requests": len(requests),
        "popular_features": requests["requested_feature"].value_counts().head(10),
        "problem_themes": requests["problem_theme"].value_counts(),
        "unique_customers": requests["customer_id"].nunique(),
        "monthly_requests": monthly_requests,
    }


def get_review_analytics():
    reviews = get_analytics_data("reviews")

    return {
        "total_reviews": len(reviews),
        "average_rating": round(reviews["rating"].mean(), 2),
        "rating_distribution": reviews["rating"].value_counts().sort_index(),
        "sentiment_distribution": reviews["sentiment_label"].value_counts(),
        "review_themes": reviews["theme_seed"].value_counts(),
        "rating_by_sentiment": reviews.groupby("sentiment_label")["rating"].mean().round(2),
    }


def get_support_analytics():
    tickets = get_analytics_data("support_tickets").copy()
    tickets["created_at"] = pd.to_datetime(tickets["created_at"])

    monthly_tickets = (
        tickets.assign(month=tickets["created_at"].dt.strftime("%Y-%m"))
        .groupby("month")
        .size()
        .reset_index(name="tickets")
    )

    return {
        "total_tickets": len(tickets),
        "priority_distribution": tickets["priority"].value_counts(),
        "status_distribution": tickets["status"].value_counts(),
        "problem_themes": tickets["theme_seed"].value_counts(),
        "monthly_tickets": monthly_tickets,
        "priority_status": pd.crosstab(tickets["priority"], tickets["status"]),
    }