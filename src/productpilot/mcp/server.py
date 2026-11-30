from typing import Any

from mcp.server.mcpserver import MCPServer

from src.productpilot.agents.analytics_agent import analytics_agent
from src.productpilot.agents.feedback_agent import feedback_agent
from src.productpilot.agents.product_strategy_agent import product_strategy_agent


# ============================================================
# PRODUCTPILOT AI - MCP SERVER
# ============================================================

mcp = MCPServer("ProductPilot AI")


# ============================================================
# TOOL 1 - ANALYTICS
# ============================================================

@mcp.tool()
def run_analytics(question: str) -> dict[str, Any]:
    """
    Execute ProductPilot quantitative analytics.

    Analyze customer metrics, product events, feature requests,
    reviews, support tickets, and database analytics.
    """
    return analytics_agent(question)


# ============================================================
# TOOL 2 - CUSTOMER FEEDBACK INTELLIGENCE
# ============================================================

@mcp.tool()
def analyze_customer_feedback(question: str, k: int = 5) -> dict[str, Any]:
    """
    Retrieve and analyze relevant customer feedback using RAG.

    Identify customer complaints, recurring themes,
    and qualitative evidence.
    """
    return feedback_agent(question, k=k)


# ============================================================
# TOOL 3 - PRODUCT STRATEGY
# ============================================================

@mcp.tool()
def generate_product_strategy(
    question: str,
    analytics_result: dict[str, Any],
    feedback_result: dict[str, Any],
) -> dict[str, Any]:
    """
    Generate evidence-based product recommendations.

    Combine quantitative analytics and qualitative feedback
    into priorities, business implications, and next steps.
    """
    return product_strategy_agent(
        question=question,
        analytics_result=analytics_result,
        feedback_result=feedback_result,
    )


# ============================================================
# START MCP SERVER
# ============================================================

if __name__ == "__main__":
    # Do not print normal messages to stdout.
    # stdout is reserved for MCP JSON-RPC communication.
    mcp.run(transport="stdio")