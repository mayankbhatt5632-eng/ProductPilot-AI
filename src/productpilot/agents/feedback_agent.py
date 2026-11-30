"""Feedback Intelligence Agent for ProductPilot AI."""

from typing import Any

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from ..rag.qa_chain import get_llm, format_context
from ..rag.retriever import retrieve_feedback


# ==========================================
# 1. STRUCTURED FEEDBACK RESULT
# ==========================================

class FeedbackAnalysis(BaseModel):
    """Structured analysis of retrieved customer feedback."""

    main_issues: list[str] = Field(
        description="Main customer problems supported by the evidence"
    )

    recurring_themes: list[str] = Field(
        description="Recurring themes observed in the retrieved records"
    )

    recommendations: list[str] = Field(
        description="Practical product investigation or improvement actions"
    )

    evidence_limitations: str = Field(
        description="Limitations of the retrieved evidence"
    )


# ==========================================
# 2. FEEDBACK ANALYSIS PROMPT
# ==========================================

FEEDBACK_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are the Feedback Intelligence Agent for ProductPilot AI.

You analyze customer reviews, support tickets, and feature requests.

Use ONLY the customer feedback evidence provided.

Your responsibilities:
1. Identify the main customer problems.
2. Identify recurring themes only when the retrieved evidence supports them.
3. Explain the customer experience and friction.
4. Suggest practical product investigation or improvement actions.
5. Never invent customer opinions, statistics, or evidence.
6. Distinguish observed customer evidence from recommendations.
7. Mention evidence limitations when the retrieved context is insufficient.
8. Reference supporting record IDs when possible.

Remember:
Retrieved records are qualitative evidence.
Do not claim that retrieved records establish the overall prevalence
of an issue across the complete dataset."""
    ),
    (
        "human",
        """Customer feedback evidence:

{context}

Product manager's question:

{question}

Analyze the evidence and return the requested structured analysis."""
    ),
])


# ==========================================
# 3. FEEDBACK INTELLIGENCE AGENT
# ==========================================

def feedback_agent(
    question: str,
    k: int = 5,
) -> dict[str, Any]:
    """Retrieve customer feedback and analyze it with Gemini."""

    print("\nPRODUCTPILOT AI - FEEDBACK INTELLIGENCE AGENT")
    print("=" * 60)

    print("Question:", question)

    # Retrieve evidence using our existing retriever.
    documents = retrieve_feedback(question, k=k)

    if not documents:

        print("\nNo relevant customer feedback found.")

        return {
            "question": question,
            "answer": "No relevant customer feedback was found.",
            "evidence": [],
            "main_issues": [],
            "recurring_themes": [],
            "recommendations": [],
            "evidence_limitations": (
                "No relevant feedback records were retrieved."
            ),
        }

    # Reuse the context formatter from the existing RAG chain.
    context = format_context(documents)

    print("\nRETRIEVED FEEDBACK EVIDENCE")
    print("=" * 60)
    print(context)

    # Structured Gemini output.
    llm = get_llm().with_structured_output(FeedbackAnalysis)

    chain = FEEDBACK_PROMPT | llm

    analysis = chain.invoke({
        "context": context,
        "question": question,
    })

    # Format analysis for display.
    print("\nMAIN CUSTOMER ISSUES")
    print("=" * 60)

    for issue in analysis.main_issues:
        print("-", issue)

    print("\nRECURRING THEMES")
    print("=" * 60)

    for theme in analysis.recurring_themes:
        print("-", theme)

    print("\nRECOMMENDATIONS")
    print("=" * 60)

    for recommendation in analysis.recommendations:
        print("-", recommendation)

    print("\nEVIDENCE LIMITATIONS")
    print("=" * 60)
    print(analysis.evidence_limitations)

    # Extract source evidence and record IDs.
    evidence = []

    for document in documents:

        metadata = document.metadata

        evidence.append({
            "record_id": metadata.get("record_id", "unknown"),
            "source": metadata.get("source", "unknown"),
            "theme": metadata.get("theme", "unknown"),
            "priority": metadata.get("priority", "unknown"),
            "feedback": document.page_content,
        })

    # Return structured data for LangGraph.
    return {
        "question": question,
        "main_issues": analysis.main_issues,
        "recurring_themes": analysis.recurring_themes,
        "recommendations": analysis.recommendations,
        "evidence_limitations": analysis.evidence_limitations,
        "evidence": evidence,
    }


# ==========================================
# 4. TEST
# ==========================================

if __name__ == "__main__":

    test_question = (
        "What are customers experiencing with delivery, "
        "and what should the product team investigate?"
    )

    result = feedback_agent(
        test_question,
        k=5,
    )

    print("\nFEEDBACK AGENT COMPLETED")
    print("=" * 60)
    print("Evidence records:", len(result["evidence"]))