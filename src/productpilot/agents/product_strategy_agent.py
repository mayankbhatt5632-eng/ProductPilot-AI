"""Product Strategy Agent for ProductPilot AI."""

from typing import Any

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from ..rag.qa_chain import get_llm


# ==========================================
# 1. STRUCTURED STRATEGY OUTPUT
# ==========================================

class ProductStrategy(BaseModel):
    """Decision-oriented product strategy synthesized from agent findings."""

    problem_statement: str = Field(
        description="Clearly defined product problem"
    )

    quantitative_insights: list[str] = Field(
        description="Insights supported by analytics results"
    )

    customer_evidence: list[str] = Field(
        description="Customer problems supported by feedback records"
    )

    business_implications: list[str] = Field(
        description="Potential implications for product and business"
    )

    recommended_action: str = Field(
        description="Primary recommended product action"
    )

    supporting_actions: list[str] = Field(
        description="Additional practical actions"
    )

    priority: str = Field(
        description="Suggested priority: High, Medium, or Low, with rationale"
    )

    confidence: str = Field(
        description="Confidence level and why the evidence supports it"
    )

    limitations: list[str] = Field(
        description="Data or evidence limitations"
    )

    next_steps: list[str] = Field(
        description="Concrete next steps for the product team"
    )


STRATEGY_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are ProductPilot AI's senior Product Strategy Agent.

Your job is NOT to repeat the Analytics Agent and Feedback Agent outputs.
Your job is to make a PRODUCT DECISION by synthesizing both.

DECISION PROCESS:

1. IDENTIFY THE TOP QUANTITATIVE OPPORTUNITY
- Examine the analytics results.
- Identify the feature, opportunity, metric, or problem most relevant to the question.
- Use RICE scores or other metrics ONLY if provided.
- Never invent or modify scores.
- Do not claim a feature has the highest score unless the supplied results
  actually establish that comparison.

2. CONNECT CUSTOMER EVIDENCE
- Identify customer complaints or recurring themes from feedback.
- Determine whether they support, partially support, or contradict
  the quantitative opportunity.
- Cite supplied record IDs when available.
- Do not invent evidence or claim a small sample represents all customers.

3. MAKE ONE CLEAR DECISION
- Select ONE primary product priority.
- Do not provide multiple competing primary priorities.
- Explain WHY this priority was selected using quantitative evidence
  and customer evidence together.
- If the two sources do not align, explicitly acknowledge the mismatch.
- If evidence is insufficient, say so honestly.

4. DEVELOP AN ACTION PLAN
Provide practical, sequential actions:
- Investigate the root cause.
- Define the product/technical solution.
- Implement the improvement.
- Validate through testing.
- Monitor success using appropriate KPIs.

5. BUSINESS IMPACT
Explain the expected business benefit as a reasonable hypothesis,
not as a proven outcome, unless the supplied data proves it.

6. PRIORITY AND CONFIDENCE
Explain the priority level and rationale.
Confidence must reflect the quality, quantity, and alignment of evidence.

STRICT RULES:
- Never invent numbers, metrics, trends, customer records, or RICE scores.
- Clearly distinguish facts, interpretations, and recommendations.
- Do not simply list analytics and feedback separately.
- Always conclude with ONE primary recommendation.
- Supporting actions must support the primary recommendation.
- If the data cannot quantify business impact, explicitly say so.
- Avoid generic recommendations.
- Be concise, practical, and decision-oriented.

Your output should help a product manager decide:
WHAT should we prioritize, WHY, and WHAT should we do next?"""
    ),
    (
        "human",
        """PRODUCT MANAGER'S QUESTION:

{question}

ANALYTICS AGENT OUTPUT:

{analytics_data}

FEEDBACK INTELLIGENCE AGENT OUTPUT:

{feedback_data}

Make ONE clear product decision by synthesizing both sources.
Do not merely summarize them separately."""
    ),
])


# ==========================================
# 3. PRODUCT STRATEGY AGENT
# ==========================================

def product_strategy_agent(
    question: str,
    analytics_result: dict[str, Any],
    feedback_result: dict[str, Any],
) -> dict[str, Any]:
    """Synthesize analytics and customer feedback into a strategy."""

    print("\nPRODUCTPILOT AI - PRODUCT STRATEGY AGENT")
    print("=" * 60)

    print("Question:", question)

    # Convert agent outputs into readable input for Gemini.
    analytics_data = str(analytics_result)
    feedback_data = str(feedback_result)

    # Generate structured strategy.
    llm = get_llm().with_structured_output(ProductStrategy)

    chain = STRATEGY_PROMPT | llm

    strategy = chain.invoke({
        "question": question,
        "analytics_data": analytics_data,
        "feedback_data": feedback_data,
    })

    # ==========================================
    # 4. DISPLAY STRATEGY
    # ==========================================

    print("\nPRODUCT PROBLEM")
    print("=" * 60)
    print(strategy.problem_statement)

    print("\nQUANTITATIVE INSIGHTS")
    print("=" * 60)

    for insight in strategy.quantitative_insights:
        print("-", insight)

    print("\nCUSTOMER EVIDENCE")
    print("=" * 60)

    for evidence in strategy.customer_evidence:
        print("-", evidence)

    print("\nBUSINESS IMPLICATIONS")
    print("=" * 60)

    for implication in strategy.business_implications:
        print("-", implication)

    print("\nPRIMARY RECOMMENDATION")
    print("=" * 60)
    print(strategy.recommended_action)

    print("\nSUPPORTING ACTIONS")
    print("=" * 60)

    for action in strategy.supporting_actions:
        print("-", action)

    print("\nPRIORITY")
    print("=" * 60)
    print(strategy.priority)

    print("\nCONFIDENCE")
    print("=" * 60)
    print(strategy.confidence)

    print("\nLIMITATIONS")
    print("=" * 60)

    for limitation in strategy.limitations:
        print("-", limitation)

    print("\nNEXT STEPS")
    print("=" * 60)

    for step in strategy.next_steps:
        print("-", step)

    # ==========================================
    # 5. RETURN STRUCTURED OUTPUT
    # ==========================================

    return {
        "question": question,
        "problem_statement": strategy.problem_statement,
        "quantitative_insights": strategy.quantitative_insights,
        "customer_evidence": strategy.customer_evidence,
        "business_implications": strategy.business_implications,
        "recommended_action": strategy.recommended_action,
        "supporting_actions": strategy.supporting_actions,
        "priority": strategy.priority,
        "confidence": strategy.confidence,
        "limitations": strategy.limitations,
        "next_steps": strategy.next_steps,
    }


# ==========================================
# 6. TEST WITH SAMPLE AGENT OUTPUTS
# ==========================================

if __name__ == "__main__":

    test_question = (
        "What delivery problems are customers experiencing, "
        "and what should the product team prioritize?"
    )

    # Sample analytics output for testing the strategy layer.
    sample_analytics = {
        "question": "Analyze delivery-related support tickets",
        "sql": "SELECT theme_seed, COUNT(*) FROM support_tickets GROUP BY theme_seed",
        "explanation": "Counts support tickets by customer problem theme.",
        "results": [
            {
                "theme_seed": "delivery",
                "count": 120,
            }
        ],
    }

    # Sample feedback-agent output for testing the strategy layer.
    sample_feedback = {
        "question": test_question,
        "main_issues": [
            "Delivery estimates change without explanation",
            "Packages arrive later than promised",
            "Packages are left at incorrect locations",
        ],
        "recurring_themes": [
            "Unexplained delivery estimate changes",
            "Delivery reliability issues",
        ],
        "recommendations": [
            "Investigate shipping estimate updates",
            "Review courier partner performance",
            "Improve proactive delivery notifications",
        ],
        "evidence_limitations": (
            "Only five retrieved records were reviewed; "
            "they do not establish overall prevalence."
        ),
        "evidence": [
            {
                "record_id": "TKT000618",
                "source": "support_ticket",
                "theme": "delivery",
            },
            {
                "record_id": "TKT000617",
                "source": "support_ticket",
                "theme": "delivery",
            },
            {
                "record_id": "TKT002381",
                "source": "support_ticket",
                "theme": "delivery",
            },
        ],
    }

    result = product_strategy_agent(
        question=test_question,
        analytics_result=sample_analytics,
        feedback_result=sample_feedback,
    )

    print("\nPRODUCT STRATEGY AGENT COMPLETED")
    print("=" * 60)