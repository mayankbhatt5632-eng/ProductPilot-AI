from src.productpilot.graph.conversation_context import ConversationContext


def test_conversation_context():

    context = ConversationContext()

    # Initially, context should be empty
    assert context.has_context() is False
    assert context.get_history() == []

    # Add first interaction
    context.add_interaction(
        question="What are the delivery problems?",
        result={"priority": "Medium"},
    )

    assert context.has_context() is True
    assert len(context.get_history()) == 1

    # Add second interaction
    context.add_interaction(
        question="What should we prioritize first?",
        result={"recommendation": "Improve delivery tracking"},
    )

    # Verify history
    history = context.get_history()

    assert len(history) == 2
    assert history[0]["question"] == "What are the delivery problems?"
    assert history[1]["question"] == "What should we prioritize first?"

    # Verify recent context
    recent = context.get_recent_context(limit=1)

    assert len(recent) == 1
    assert recent[0]["question"] == "What should we prioritize first?"

    # Verify formatted context
    formatted = context.format_context(limit=2)

    assert "What are the delivery problems?" in formatted
    assert "What should we prioritize first?" in formatted
    assert "Medium" in formatted
    assert "Improve delivery tracking" in formatted

    print("\nFormatted Context:")
    print(formatted)

    # Clear history
    context.clear_history()

    assert context.has_context() is False
    assert context.get_history() == []

    print("\nAll ConversationContext tests passed!")


if __name__ == "__main__":
    test_conversation_context()