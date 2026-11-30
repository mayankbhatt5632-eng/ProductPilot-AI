from typing import Any


# ============================================================
# PRODUCTPILOT AI - CONVERSATION CONTEXT
# ============================================================

class ConversationContext:
    """
    Maintains compact, meaningful conversation history for ProductPilot AI.

    Instead of storing entire agent outputs, it extracts important
    information that can help answer future follow-up questions.
    """

    MAX_HISTORY = 5
    MAX_ITEMS_PER_SECTION = 3
    MAX_TEXT_LENGTH = 300

    def __init__(self):
        self.history: list[dict[str, Any]] = []

    # --------------------------------------------------------
    # TEXT HELPERS
    # --------------------------------------------------------

    def _shorten(self, value: Any, limit: int = MAX_TEXT_LENGTH) -> str:
        """Convert a value to a short readable string."""

        text = str(value)

        if len(text) > limit:
            return text[:limit] + "..."

        return text

    def _compact_list(self, values: Any) -> list[str]:
        """Keep only a few important items from a list."""

        if not isinstance(values, list):
            return []

        return [
            self._shorten(item)
            for item in values[:self.MAX_ITEMS_PER_SECTION]
        ]

    # --------------------------------------------------------
    # ANALYTICS SUMMARY
    # --------------------------------------------------------

    def _summarize_analytics(self, analytics: Any) -> dict[str, Any]:
        """Extract important analytics information."""

        if not isinstance(analytics, dict):
            return {}

        summary = {}

        if analytics.get("explanation"):
            summary["explanation"] = self._shorten(
                analytics["explanation"]
            )

        results = analytics.get("results")

        if isinstance(results, list) and results:
            summary["key_results"] = [
                self._compact_value(row)
                for row in results[:self.MAX_ITEMS_PER_SECTION]
            ]

        if analytics.get("summary"):
            summary["summary"] = self._shorten(
                analytics["summary"]
            )

        return summary

    # --------------------------------------------------------
    # FEEDBACK SUMMARY
    # --------------------------------------------------------

    def _summarize_feedback(self, feedback: Any) -> dict[str, Any]:
        """Extract customer feedback insights."""

        if not isinstance(feedback, dict):
            return {}

        summary = {}

        if feedback.get("main_issues"):
            summary["main_issues"] = self._compact_list(
                feedback["main_issues"]
            )

        if feedback.get("recurring_themes"):
            summary["recurring_themes"] = self._compact_list(
                feedback["recurring_themes"]
            )

        if feedback.get("recommendations"):
            summary["recommendations"] = self._compact_list(
                feedback["recommendations"]
            )

        if feedback.get("evidence_limitations"):
            summary["limitations"] = self._shorten(
                feedback["evidence_limitations"]
            )

        return summary

    # --------------------------------------------------------
    # STRATEGY SUMMARY
    # --------------------------------------------------------

    def _summarize_strategy(self, strategy: Any) -> dict[str, Any]:
        """Extract important product strategy information."""

        if not isinstance(strategy, dict):
            return {}

        summary = {}

        fields = {
            "problem_statement": "problem_statement",
            "recommended_action": "recommended_action",
            "priority": "priority",
            "confidence": "confidence",
        }

        for source_key, target_key in fields.items():
            if strategy.get(source_key):
                summary[target_key] = self._shorten(
                    strategy[source_key]
                )

        if strategy.get("quantitative_insights"):
            summary["quantitative_insights"] = self._compact_list(
                strategy["quantitative_insights"]
            )

        if strategy.get("customer_evidence"):
            summary["customer_evidence"] = self._compact_list(
                strategy["customer_evidence"]
            )

        if strategy.get("supporting_actions"):
            summary["supporting_actions"] = self._compact_list(
                strategy["supporting_actions"]
            )

        if strategy.get("next_steps"):
            summary["next_steps"] = self._compact_list(
                strategy["next_steps"]
            )

        if strategy.get("limitations"):
            summary["limitations"] = self._compact_list(
                strategy["limitations"]
            )

        return summary

    # --------------------------------------------------------
    # APPROVAL SUMMARY
    # --------------------------------------------------------

    def _summarize_approval(self, approval: Any) -> dict[str, Any]:
        """Keep the human approval decision."""

        if not isinstance(approval, dict):
            return {}

        summary = {}

        if "approved" in approval:
            summary["approved"] = approval["approved"]

        if approval.get("decision"):
            summary["decision"] = approval["decision"]

        return summary

    # --------------------------------------------------------
    # GENERIC VALUE COMPACTION
    # --------------------------------------------------------

    def _compact_value(self, value: Any) -> Any:
        """Compact generic values without retaining large content."""

        if isinstance(value, dict):
            compacted = {}

            for key, item in list(value.items())[:6]:
                compacted[key] = self._shorten(item, 150)

            return compacted

        if isinstance(value, list):
            return self._compact_list(value)

        return self._shorten(value)

    # --------------------------------------------------------
    # SUMMARIZE RESULT
    # --------------------------------------------------------

    def _summarize_result(self, result: dict[str, Any]) -> dict[str, Any]:
        """Create an intelligent summary of workflow results."""

        if not isinstance(result, dict):
            return {"result": self._shorten(result)}

        summary = {}

        analytics = result.get("analytics_result")
        feedback = result.get("feedback_result")
        strategy = result.get("strategy_result")
        approval = result.get("approval_result")

        if analytics:
            analytics_summary = self._summarize_analytics(analytics)

            if analytics_summary:
                summary["analytics"] = analytics_summary

        if feedback:
            feedback_summary = self._summarize_feedback(feedback)

            if feedback_summary:
                summary["customer_feedback"] = feedback_summary

        if strategy:
            strategy_summary = self._summarize_strategy(strategy)

            if strategy_summary:
                summary["product_strategy"] = strategy_summary

        if approval:
            approval_summary = self._summarize_approval(approval)

            if approval_summary:
                summary["human_approval"] = approval_summary

        if result.get("error"):
            summary["error"] = self._shorten(result["error"])

        # Support simpler results used by standalone tests.
        if not summary:
            summary = {
                key: self._compact_value(value)
                for key, value in result.items()
                if value is not None
            }

        return summary

    # --------------------------------------------------------
    # ADD CONVERSATION
    # --------------------------------------------------------

    def add_interaction(
        self,
        question: str,
        result: dict[str, Any],
    ) -> None:
        """Store a question and its compact summary."""

        interaction = {
            "question": question,
            "result": self._summarize_result(result),
        }

        self.history.append(interaction)

        # Keep only the most recent interactions.
        self.history = self.history[-self.MAX_HISTORY:]

    # --------------------------------------------------------
    # GET CONVERSATION HISTORY
    # --------------------------------------------------------

    def get_history(self) -> list[dict[str, Any]]:
        """Return conversation history."""

        return self.history

    # --------------------------------------------------------
    # GET RECENT CONTEXT
    # --------------------------------------------------------

    def get_recent_context(self, limit: int = 3) -> list[dict[str, Any]]:
        """Return recent interactions."""

        if limit <= 0:
            return []

        return self.history[-limit:]

    # --------------------------------------------------------
    # FORMAT CONTEXT
    # --------------------------------------------------------

    def format_context(self, limit: int = 3) -> str:
        """Format recent conversation summaries for the agents."""

        recent = self.get_recent_context(limit)

        if not recent:
            return ""

        formatted_context = []

        for interaction in recent:
            formatted_context.append(
                f"Previous question: {interaction['question']}\n"
                f"Previous insights: {interaction['result']}"
            )

        return "\n\n".join(formatted_context)

    # --------------------------------------------------------
    # CLEAR CONVERSATION
    # --------------------------------------------------------

    def clear_history(self) -> None:
        """Clear conversation history."""

        self.history.clear()

    # --------------------------------------------------------
    # CHECK CONTEXT
    # --------------------------------------------------------

    def has_context(self) -> bool:
        """Check whether conversation history exists."""

        return len(self.history) > 0