"""Theme-aware, relevance-first semantic retrieval for ProductPilot AI."""

from difflib import SequenceMatcher
import re

from .vector_store import get_vector_store


# ==========================================
# 1. TEXT NORMALIZATION
# ==========================================

def normalize_text(text: str) -> str:
    """Normalize text for similarity and duplicate detection."""

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def extract_feedback_text(document) -> str:
    """Extract the main feedback text from a document."""

    content = document.page_content

    patterns = [
        r"Feedback:\s*(.*)",
        r"Customer Issue:\s*(.*)",
        r"Customer Feedback:\s*(.*)",
    ]

    for pattern in patterns:
        match = re.search(
            pattern,
            content,
            re.IGNORECASE | re.DOTALL,
        )

        if match:
            return normalize_text(match.group(1))

    return normalize_text(content)


def clean_for_duplicate_detection(text: str) -> str:
    """Remove repetitive generic wording before comparing feedback."""

    text = normalize_text(text)

    generic_phrases = [
        "the experience was frustrating from the start",
        "it took more effort than it should have",
        "i would like the team to address this",
        "i would like the team to improve this",
        "overall the experience was frustrating",
    ]

    for phrase in generic_phrases:
        text = text.replace(phrase, " ")

    text = re.sub(r"\s+", " ", text).strip()

    return text


# ==========================================
# 2. THEME DETECTION
# ==========================================

THEME_KEYWORDS = {
    "checkout": [
        "checkout",
        "check out",
        "order total",
        "cart",
        "ordering",
        "order confirmation",
    ],
    "payments": [
        "payment",
        "payments",
        "pay",
        "paid",
        "payment processing",
        "transaction",
    ],
    "delivery": [
        "delivery",
        "deliver",
        "shipping",
        "shipment",
        "tracking",
        "delivery estimate",
    ],
    "pricing": [
        "price",
        "pricing",
        "cost",
        "discount",
        "expensive",
        "fee",
    ],
    "search": [
        "search",
        "finding products",
        "search results",
        "product discovery",
    ],
    "product": [
        "product",
        "product details",
        "description",
        "information",
    ],
    "returns": [
        "return",
        "refund",
        "exchange",
        "replacement",
    ],
    "account": [
        "account",
        "login",
        "log in",
        "sign in",
        "password",
        "profile",
    ],
}


RELATED_THEMES = {
    "checkout": {"payments"},
    "payments": {"checkout"},
    "delivery": {"checkout"},
    "pricing": {"checkout"},
    "search": {"product"},
    "product": {"search"},
    "returns": {"delivery", "payments"},
    "account": set(),
}


def detect_query_themes(query: str) -> set[str]:
    """Detect themes explicitly mentioned in the user's question."""

    query_lower = query.lower()

    detected_themes = set()

    for theme, keywords in THEME_KEYWORDS.items():

        if any(keyword in query_lower for keyword in keywords):
            detected_themes.add(theme)

    return detected_themes


# ==========================================
# 3. RELEVANCE SCORING
# ==========================================

def calculate_adjusted_score(
    document,
    original_score: float,
    query_themes: set[str],
) -> float:
    """Adjust semantic score using available feedback metadata."""

    adjusted_score = original_score

    document_theme = str(
        document.metadata.get("theme", "")
    ).lower().strip()

    if not query_themes or not document_theme:
        return adjusted_score

    # Strong preference for matching themes.
    if document_theme in query_themes:
        adjusted_score += 0.04

    # Allow related themes to remain relevant.
    elif any(
        document_theme in RELATED_THEMES.get(theme, set())
        for theme in query_themes
    ):
        adjusted_score += 0.02

    # Penalize unrelated themes without completely discarding them.
    else:
        adjusted_score -= 0.025

    return adjusted_score


# ==========================================
# 4. DUPLICATE DETECTION
# ==========================================

def token_similarity(
    text1: str,
    text2: str,
) -> float:
    """Calculate similarity based on meaningful token overlap."""

    words1 = set(text1.split())
    words2 = set(text2.split())

    if not words1 or not words2:
        return 0.0

    intersection = words1.intersection(words2)
    union = words1.union(words2)

    return len(intersection) / len(union)


def is_duplicate(
    candidate_text: str,
    selected_texts: list[str],
    threshold: float = 0.82,
) -> bool:
    """Detect exact and near-duplicate feedback."""

    if not candidate_text:
        return True

    candidate = clean_for_duplicate_detection(candidate_text)

    if not candidate:
        return True

    for existing_text in selected_texts:

        existing = clean_for_duplicate_detection(existing_text)

        if not existing:
            continue

        sequence_similarity = SequenceMatcher(
            None,
            candidate,
            existing,
        ).ratio()

        overlap_similarity = token_similarity(
            candidate,
            existing,
        )

        if (
            sequence_similarity >= threshold
            or overlap_similarity >= threshold
        ):
            return True

    return False


# ==========================================
# 5. RETRIEVAL ENGINE
# ==========================================

def retrieve_feedback(
    query: str,
    k: int = 5,
):
    """Retrieve relevant, diverse customer feedback."""

    vector_store = get_vector_store()

    # Retrieve a larger pool to allow filtering and reranking.
    candidate_count = max(k * 10, 50)

    results = vector_store.similarity_search_with_relevance_scores(
        query,
        k=candidate_count,
    )

    query_themes = detect_query_themes(query)

    # Theme-aware reranking.
    reranked_results = []

    for document, original_score in results:

        adjusted_score = calculate_adjusted_score(
            document,
            original_score,
            query_themes,
        )

        reranked_results.append(
            (
                document,
                original_score,
                adjusted_score,
            )
        )

    reranked_results.sort(
        key=lambda item: item[2],
        reverse=True,
    )

    selected_documents = []
    selected_texts = []

    for document, original_score, adjusted_score in reranked_results:

        feedback_text = extract_feedback_text(document)

        if is_duplicate(
            feedback_text,
            selected_texts,
        ):
            continue

        selected_documents.append(document)
        selected_texts.append(feedback_text)

        if len(selected_documents) >= k:
            break

    return selected_documents


# ==========================================
# 6. RETRIEVAL DISPLAY / DEBUGGING
# ==========================================

def display_results(
    query: str,
    k: int = 5,
):
    """Display theme-aware retrieval results for inspection."""

    vector_store = get_vector_store()

    candidate_count = max(k * 10, 50)

    results = vector_store.similarity_search_with_relevance_scores(
        query,
        k=candidate_count,
    )

    query_themes = detect_query_themes(query)

    reranked_results = []

    for document, original_score in results:

        adjusted_score = calculate_adjusted_score(
            document,
            original_score,
            query_themes,
        )

        reranked_results.append(
            (
                document,
                original_score,
                adjusted_score,
            )
        )

    reranked_results.sort(
        key=lambda item: item[2],
        reverse=True,
    )

    selected = []
    selected_texts = []

    for document, original_score, adjusted_score in reranked_results:

        feedback_text = extract_feedback_text(document)

        if is_duplicate(
            feedback_text,
            selected_texts,
        ):
            continue

        selected.append(
            (
                document,
                original_score,
                adjusted_score,
            )
        )

        selected_texts.append(feedback_text)

        if len(selected) >= k:
            break

    print("\nPRODUCTPILOT AI - THEME-AWARE RETRIEVAL")
    print("=" * 70)
    print(f"Question: {query}")
    print(f"Detected Themes: {query_themes}")
    print("=" * 70)

    if not selected:
        print("No relevant feedback found.")
        return

    for index, (
        document,
        original_score,
        adjusted_score,
    ) in enumerate(selected, start=1):

        metadata = document.metadata

        source = metadata.get(
            "source",
            "unknown",
        )

        theme = metadata.get(
            "theme",
            "unknown",
        )

        record_id = metadata.get(
            "record_id",
            "unknown",
        )

        print(f"\nRESULT {index}")
        print("-" * 50)
        print(f"Original Score: {original_score:.4f}")
        print(f"Adjusted Score: {adjusted_score:.4f}")
        print(f"Source: {source}")
        print(f"Theme: {theme}")
        print(f"Record ID: {record_id}")
        print(document.page_content)

        print("\nMetadata:")
        print(metadata)


# ==========================================
# 7. TEST
# ==========================================

if __name__ == "__main__":

    test_query = (
        "What problems are customers facing during checkout?"
    )

    display_results(
        test_query,
        k=5,
    )