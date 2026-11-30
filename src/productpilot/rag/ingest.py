
"""Document ingestion for ProductPilot AI RAG pipeline."""

import pandas as pd
from langchain_core.documents import Document

from ..analytics import load_table


def safe_text(value) -> str:
    """Convert a database value into clean text."""
    if pd.isna(value):
        return ""
    return str(value).strip()


def load_feedback_documents() -> list[Document]:
    """
    Extract customer feedback from PostgreSQL
    and convert it into LangChain Documents.
    """

    documents = []

    # 1. Load customer reviews
    reviews = load_table("reviews")

    for _, row in reviews.iterrows():
        content = (
            f"Customer Review\n"
            f"Rating: {safe_text(row['rating'])}/5\n"
            f"Sentiment: {safe_text(row['sentiment_label'])}\n"
            f"Theme: {safe_text(row['theme_seed'])}\n"
            f"Feedback: {safe_text(row['review_text'])}"
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": "review",
                    "record_id": safe_text(row["review_id"]),
                    "theme": safe_text(row["theme_seed"]),
                    "sentiment": safe_text(row["sentiment_label"]),
                },
            )
        )

    # 2. Load support tickets
    tickets = load_table("support_tickets")

    for _, row in tickets.iterrows():
        content = (
            f"Customer Support Ticket\n"
            f"Priority: {safe_text(row['priority'])}\n"
            f"Status: {safe_text(row['status'])}\n"
            f"Theme: {safe_text(row['theme_seed'])}\n"
            f"Customer Issue: {safe_text(row['ticket_text'])}"
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": "support_ticket",
                    "record_id": safe_text(row["ticket_id"]),
                    "theme": safe_text(row["theme_seed"]),
                    "priority": safe_text(row["priority"]),
                },
            )
        )

    # 3. Load feature requests
    requests = load_table("feature_requests")

    for _, row in requests.iterrows():
        content = (
            f"Customer Feature Request\n"
            f"Requested Feature: {safe_text(row['requested_feature'])}\n"
            f"Problem Theme: {safe_text(row['problem_theme'])}\n"
            f"Customer Feedback: {safe_text(row['request_text'])}"
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": "feature_request",
                    "record_id": safe_text(row["request_id"]),
                    "theme": safe_text(row["problem_theme"]),
                    "feature": safe_text(row["requested_feature"]),
                },
            )
        )

    return documents


if __name__ == "__main__":
    feedback_documents = load_feedback_documents()

    print("\nPRODUCTPILOT AI - DOCUMENT INGESTION")
    print("=" * 50)
    print(f"Total documents extracted: {len(feedback_documents)}")

    if feedback_documents:
        print("\nSample document:")
        print(feedback_documents[0].page_content)
        print("\nMetadata:")
        print(feedback_documents[0].metadata)
