from typing import Any


def request_human_approval(recommendation: dict[str, Any]) -> dict[str, Any]:
    """
    Request human approval before a product recommendation proceeds.
    """

    print("\n" + "=" * 60)
    print("HUMAN APPROVAL REQUIRED")
    print("=" * 60)

    print("\nAI PRODUCT RECOMMENDATION:")
    print(recommendation.get("recommended_action", "No recommendation provided"))

    print("\nPriority:")
    print(recommendation.get("priority", "Not specified"))

    print("\nConfidence:")
    print(recommendation.get("confidence", "Not specified"))

    print("\nSupporting Actions:")
    for action in recommendation.get("supporting_actions", []):
        print(f"- {action}")

    print("\n" + "=" * 60)

    while True:
        decision = input("Approve this recommendation? (yes/no): ").strip().lower()

        if decision in {"yes", "y"}:
            return {
                "approved": True,
                "decision": "approved",
                "recommendation": recommendation,
            }

        elif decision in {"no", "n"}:
            return {
                "approved": False,
                "decision": "rejected",
                "recommendation": recommendation,
            }

        print("Invalid input. Please enter yes or no.")