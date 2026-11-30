"""Generate realistic, fully synthetic ShopSphere product datasets."""

from __future__ import annotations

import numpy as np
import pandas as pd

from src.productpilot.config import RAW_DATA_DIR, RANDOM_SEED


def generate_data() -> None:
    rng = np.random.default_rng(RANDOM_SEED)
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Customers
    n_customers = 5_000
    customers = pd.DataFrame({
        "customer_id": [f"C{i:05d}" for i in range(1, n_customers + 1)],
        "signup_date": pd.to_datetime("2024-01-01") + pd.to_timedelta(
            rng.integers(0, 650, n_customers), unit="D"
        ),
        "country": rng.choice(["India", "USA", "UK", "Canada"], n_customers, p=[.65, .18, .10, .07]),
        "device_type": rng.choice(["mobile", "desktop", "tablet"], n_customers, p=[.68, .27, .05]),
        "acquisition_channel": rng.choice(
            ["organic", "paid_search", "paid_social", "referral", "email"],
            n_customers, p=[.30, .24, .20, .16, .10]
        ),
    })

    # Reviews: intentionally inject recurring checkout, search and mobile themes.
    review_templates = {
        "checkout": [
            "Checkout has too many steps and takes too long.",
            "Delivery charges appear too late in checkout.",
            "Payment failed when I tried to place my order.",
            "I abandoned my cart because checkout was confusing.",
        ],
        "search": [
            "Search results are irrelevant even for exact product names.",
            "Filters reset whenever I return to the results page.",
            "It is difficult to find products in the catalogue.",
        ],
        "mobile": [
            "The mobile app is slow when opening product pages.",
            "Buttons overlap on my phone screen.",
            "The app freezes while browsing on mobile.",
        ],
        "notifications": [
            "I receive too many promotional notifications.",
            "Order updates are delayed or missing.",
            "I want more control over notification preferences.",
        ],
        "positive": [
            "The product range is excellent and ordering was easy.",
            "I had a smooth shopping experience.",
            "Delivery was quick and the app was easy to use.",
        ],
    }
    themes = np.array(["checkout", "search", "mobile", "notifications", "positive"])
    theme_probs = [.31, .22, .21, .13, .13]
    review_rows = []
    for i in range(1, 10_001):
        theme = rng.choice(themes, p=theme_probs)
        template = rng.choice(review_templates[theme])
        sentiment = "positive" if theme == "positive" else (
            "neutral" if rng.random() < .12 else "negative"
        )
        rating = int(rng.choice([1, 2, 3, 4, 5], p=[.30, .28, .18, .14, .10])) if sentiment == "negative" else (
            int(rng.choice([3, 4, 5], p=[.2, .4, .4])) if sentiment == "neutral" else int(rng.choice([4, 5]))
        )
        review_rows.append({
            "review_id": f"R{i:05d}",
            "customer_id": f"C{int(rng.integers(1, n_customers + 1)):05d}",
            "review_date": pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365))),
            "rating": rating,
            "sentiment_label": sentiment,
            "theme_seed": theme,
            "review_text": template,
        })
    reviews = pd.DataFrame(review_rows)

    # Support tickets
    ticket_templates = {
        "checkout": "Customer reports checkout friction or unexpected delivery fee.",
        "search": "Customer cannot find the intended item using product search.",
        "mobile": "Customer reports slow or broken mobile experience.",
        "notifications": "Customer reports notification frequency or delivery issue.",
    }
    ticket_rows = []
    for i in range(1, 3_001):
        theme = rng.choice(list(ticket_templates), p=[.36, .24, .25, .15])
        ticket_rows.append({
            "ticket_id": f"T{i:05d}",
            "customer_id": f"C{int(rng.integers(1, n_customers + 1)):05d}",
            "created_at": pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365))),
            "priority": rng.choice(["low", "medium", "high"], p=[.25, .50, .25]),
            "status": rng.choice(["open", "resolved", "pending"], p=[.18, .68, .14]),
            "theme_seed": theme,
            "ticket_text": ticket_templates[theme],
        })
    tickets = pd.DataFrame(ticket_rows)

    # Product events: synthetic behavioural events for funnel and engagement analysis.
    event_types = ["app_open", "product_view", "search", "add_to_cart", "checkout_started", "purchase"]
    event_probs = [.23, .30, .14, .13, .11, .09]
    n_events = 50_000
    events = pd.DataFrame({
        "event_id": [f"E{i:06d}" for i in range(1, n_events + 1)],
        "customer_id": [f"C{x:05d}" for x in rng.integers(1, n_customers + 1, n_events)],
        "event_timestamp": pd.Timestamp("2025-01-01") + pd.to_timedelta(
            rng.integers(0, 365 * 24 * 60, n_events), unit="m"
        ),
        "event_type": rng.choice(event_types, n_events, p=event_probs),
        "device_type": rng.choice(["mobile", "desktop", "tablet"], n_events, p=[.68, .27, .05]),
        "session_id": [f"S{x:06d}" for x in rng.integers(1, 15_001, n_events)],
    })

    # Feature requests seeded from observed themes.
    feature_catalogue = [
        ("F001", "One-page checkout", "checkout", "Reduce checkout steps and friction"),
        ("F002", "Upfront delivery fee display", "checkout", "Show delivery charges before checkout"),
        ("F003", "Saved payment methods", "checkout", "Make repeat purchases easier"),
        ("F004", "Improved product search relevance", "search", "Return more relevant search results"),
        ("F005", "Persistent search filters", "search", "Keep filters applied while browsing"),
        ("F006", "Mobile performance improvements", "mobile", "Improve mobile page loading and responsiveness"),
        ("F007", "Mobile layout fixes", "mobile", "Fix overlapping and inaccessible mobile controls"),
        ("F008", "Notification preferences centre", "notifications", "Let customers control notification types"),
        ("F009", "Reliable order status alerts", "notifications", "Improve order update delivery"),
        ("F010", "Personalised product discovery", "search", "Improve product discovery using preferences"),
    ]
    counts = reviews["theme_seed"].value_counts().to_dict()
    feature_rows = []
    for fid, name, theme, description in feature_catalogue:
        reach = int(max(100, counts.get(theme, 0) * rng.uniform(.55, 1.35)))
        impact = int(rng.choice([1, 2, 3], p=[.25, .50, .25]))
        confidence = int(rng.choice([60, 70, 80, 90, 100]))
        effort = float(rng.choice([2, 3, 5, 8, 13]))
        feature_rows.append({
            "feature_id": fid,
            "feature_name": name,
            "problem_theme": theme,
            "description": description,
            "reach_per_quarter": reach,
            "impact": impact,
            "confidence_pct": confidence,
            "effort_person_months": effort,
            "business_objective": "Improve customer experience and retention",
        })
    features = pd.DataFrame(feature_rows)

    # Individual customer-submitted feature requests linked to candidate themes.
    request_rows = []
    catalogue_by_theme = {theme: (fid, name) for fid, name, theme, _ in feature_catalogue}
    request_themes = list(catalogue_by_theme)
    request_probs = np.array([.36, .24, .25, .15])
    request_probs = request_probs / request_probs.sum()
    for i in range(1, 501):
        theme = rng.choice(request_themes, p=request_probs)
        feature_id, feature_name = catalogue_by_theme[theme]
        request_rows.append({
            "request_id": f"FR{i:04d}",
            "customer_id": f"C{int(rng.integers(1, n_customers + 1)):05d}",
            "submitted_at": pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365))),
            "feature_id": feature_id,
            "requested_feature": feature_name,
            "problem_theme": theme,
            "request_text": f"Please improve {feature_name.lower()} because this affects my shopping experience.",
        })
    feature_requests = pd.DataFrame(request_rows)

    datasets = {
        "customers.csv": customers,
        "reviews.csv": reviews,
        "support_tickets.csv": tickets,
        "product_events.csv": events,
        "feature_requests.csv": feature_requests,
        "product_features.csv": features,
    }
    for filename, frame in datasets.items():
        frame.to_csv(RAW_DATA_DIR / filename, index=False)
        print(f"Created {filename}: {len(frame):,} rows")

    print(f"\nSynthetic data saved to: {RAW_DATA_DIR}")


if __name__ == "__main__":
    generate_data()
