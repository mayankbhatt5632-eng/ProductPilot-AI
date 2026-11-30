
"""Relational database schema for ProductPilot AI."""

from sqlalchemy import (
    Column,
    String,
    Integer,
    Float,
    Date,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Index,
    Text,
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String(20), primary_key=True)
    signup_date = Column(Date, nullable=False)
    country = Column(String(100), nullable=False)
    device_type = Column(String(30), nullable=False)
    acquisition_channel = Column(String(50), nullable=False)


class ProductFeature(Base):
    __tablename__ = "product_features"

    feature_id = Column(String(20), primary_key=True)
    feature_name = Column(String(255), nullable=False)
    problem_theme = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    reach_per_quarter = Column(Integer, nullable=False)
    impact = Column(Integer, nullable=False)
    confidence_pct = Column(Integer, nullable=False)
    effort_person_months = Column(Float, nullable=False)
    business_objective = Column(Text, nullable=False)

    __table_args__ = (
        CheckConstraint(
            "reach_per_quarter >= 0",
            name="ck_feature_reach_nonnegative",
        ),
        CheckConstraint(
            "impact >= 0",
            name="ck_feature_impact_nonnegative",
        ),
        CheckConstraint(
            "confidence_pct BETWEEN 0 AND 100",
            name="ck_feature_confidence_range",
        ),
        CheckConstraint(
            "effort_person_months > 0",
            name="ck_feature_effort_positive",
        ),
    )


class FeatureRequest(Base):
    __tablename__ = "feature_requests"

    request_id = Column(String(20), primary_key=True)
    customer_id = Column(
        String(20),
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    submitted_at = Column(DateTime, nullable=False)
    feature_id = Column(
        String(20),
        ForeignKey("product_features.feature_id"),
        nullable=False,
    )
    requested_feature = Column(String(255), nullable=False)
    problem_theme = Column(String(100), nullable=False)
    request_text = Column(Text, nullable=False)


class ProductEvent(Base):
    __tablename__ = "product_events"

    event_id = Column(String(20), primary_key=True)
    customer_id = Column(
        String(20),
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    event_timestamp = Column(DateTime, nullable=False)
    event_type = Column(String(100), nullable=False)
    device_type = Column(String(30), nullable=False)
    session_id = Column(String(30), nullable=False)


class Review(Base):
    __tablename__ = "reviews"

    review_id = Column(String(20), primary_key=True)
    customer_id = Column(
        String(20),
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    review_date = Column(Date, nullable=False)
    rating = Column(Integer, nullable=False)
    sentiment_label = Column(String(30), nullable=False)
    theme_seed = Column(String(100), nullable=False)
    review_text = Column(Text, nullable=False)

    __table_args__ = (
        CheckConstraint(
            "rating BETWEEN 1 AND 5",
            name="ck_review_rating_range",
        ),
    )


class SupportTicket(Base):
    __tablename__ = "support_tickets"

    ticket_id = Column(String(20), primary_key=True)
    customer_id = Column(
        String(20),
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    created_at = Column(Date, nullable=False)
    priority = Column(String(30), nullable=False)
    status = Column(String(50), nullable=False)
    theme_seed = Column(String(100), nullable=False)
    ticket_text = Column(Text, nullable=False)


# Indexes for common customer and product analysis queries.
Index("ix_reviews_customer_id", Review.customer_id)
Index("ix_reviews_review_date", Review.review_date)
Index("ix_events_customer_id", ProductEvent.customer_id)
Index("ix_events_timestamp", ProductEvent.event_timestamp)
Index("ix_requests_customer_id", FeatureRequest.customer_id)
Index("ix_requests_feature_id", FeatureRequest.feature_id)
Index("ix_tickets_customer_id", SupportTicket.customer_id)
Index("ix_tickets_created_at", SupportTicket.created_at)
