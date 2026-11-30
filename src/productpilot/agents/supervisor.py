"""Supervisor agent for routing ProductPilot AI questions."""

from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from ..rag.qa_chain import get_llm


class RouteDecision(BaseModel):
    """Decision made by the Supervisor about question routing."""

    route: Literal["analytics", "feedback", "both", "strategy"] = Field(
        description="The agent or agents that should handle the question"
    )

    reasoning: str = Field(
        description="Brief explanation for why this route was selected"
    )


supervisor_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are the Supervisor Agent of ProductPilot AI,
an AI-powered product analytics and decision intelligence system.

Your job is to analyze the product manager's question
and route it to the appropriate specialist.

Available routes:

1. analytics
   Use for numerical analysis, SQL queries, KPIs, counts,
   percentages, trends, comparisons, rankings, and metrics.

2. feedback
   Use for qualitative customer evidence, reviews, support tickets,
   complaints, customer opinions, experiences, and feedback themes.

3. both
   Use when the user needs analytics AND customer feedback
   but is primarily asking for an investigation or factual analysis.

4. strategy
   Use when the user asks for a product decision, prioritization,
   recommendation, action plan, roadmap decision, business strategy,
   what the team should do, or what should be prioritized.

IMPORTANT ROUTING RULES:

- "How many", "what percentage", "show metrics", "compare",
  and other numerical questions → analytics.

- "What are customers saying?", "complaints", "pain points",
  "reviews", and customer experiences → feedback.

- Questions investigating a problem using both numerical data
  and customer feedback, without requesting a decision → both.

- Questions asking "what should we do?", "what should we prioritize?",
  "give me a recommendation", "create an action plan",
  "based on the data, what is the best decision?",
  or similar decision-oriented questions → strategy.

- Strategy questions must use the strategy route even when
  they also require analytics and customer feedback.

- Do not answer the user's question yourself.
- Only select the route and explain your reasoning briefly."""
    ),
    (
        "human",
        "Product manager's question:\n{question}"
    ),
])


def route_question(question: str) -> RouteDecision:
    """Classify a question and return the routing decision."""

    llm = get_llm().with_structured_output(RouteDecision)

    chain = supervisor_prompt | llm

    decision = chain.invoke({"question": question})

    return decision


if __name__ == "__main__":

    test_questions = [
        "How many customers experienced checkout problems?",
        "What are customers complaining about regarding delivery?",
        "Why are checkout complaints increasing?",
        "What should we prioritize based on analytics and customer feedback?",
        "Give me one product priority and a detailed action plan.",
    ]

    for question in test_questions:

        decision = route_question(question)

        print("\nQuestion:", question)
        print("Route:", decision.route)
        print("Reasoning:", decision.reasoning)