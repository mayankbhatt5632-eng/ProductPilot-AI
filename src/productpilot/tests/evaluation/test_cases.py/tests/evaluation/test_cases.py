# ProductPilot AI - Evaluation Test Cases

TEST_CASES = [
    {
        "category": "analytics",
        "question": "How many customers do we have?",
        "expected_route": "analytics",
        "expected_answer": "5000",
    },
    {
        "category": "feedback",
        "question": "What are customers complaining about most?",
        "expected_route": "feedback",
        "expected_answer": "delivery estimates",
    },
    {
        "category": "strategy",
        "question": "Considering the quantitative RICE scores and customer complaints, what should we prioritize?",
        "expected_route": "strategy",
        "expected_answer": "Delivery fee estimator",
    },
    {
        "category": "analytics",
        "question": "What is the average customer rating?",
        "expected_route": "analytics",
        "expected_answer": "rating",
    },
    {
        "category": "feedback",
        "question": "What do customers say about product descriptions?",
        "expected_route": "feedback",
        "expected_answer": "product descriptions",
    },
]