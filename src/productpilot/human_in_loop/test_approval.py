from src.productpilot.human_in_loop.approval import request_human_approval


def main():
    sample_recommendation = {
        "recommended_action": (
            "Improve delivery estimate notifications and tracking reliability."
        ),
        "priority": "High",
        "confidence": "Medium",
        "supporting_actions": [
            "Investigate delivery tracking integration failures.",
            "Notify customers when delivery estimates change.",
            "Review courier delivery accuracy.",
        ],
    }

    result = request_human_approval(sample_recommendation)

    print("\nAPPROVAL RESULT")
    print("=" * 40)
    print(result)


if __name__ == "__main__":
    main()