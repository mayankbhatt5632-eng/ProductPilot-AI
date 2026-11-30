from typing import TypedDict, Optional

from langgraph.graph import StateGraph, END

from src.productpilot.agents.supervisor import route_question
from src.productpilot.agents.analytics_agent import analytics_agent
from src.productpilot.agents.feedback_agent import feedback_agent
from src.productpilot.agents.product_strategy_agent import product_strategy_agent
from src.productpilot.human_in_loop.approval import request_human_approval
from src.productpilot.graph.conversation_context import ConversationContext


# ============================================================
# PRODUCTPILOT AI - LANGGRAPH STATE
# ============================================================

class ProductPilotState(TypedDict):
    question: str
    contextual_question: str
    route: Optional[str]
    analytics_result: Optional[dict]
    feedback_result: Optional[dict]
    strategy_result: Optional[dict]
    approval_result: Optional[dict]
    error: Optional[str]


# ============================================================
# SUPERVISOR NODE
# ============================================================

def supervisor_node(state: ProductPilotState):
    """Determine which agents should handle the contextual question."""

    route_result = route_question(state["contextual_question"])

    return {
        "route": route_result.route,
    }


# ============================================================
# ANALYTICS AGENT NODE
# ============================================================

def analytics_node(state: ProductPilotState):
    """Execute the Analytics Agent using conversation context."""

    result = analytics_agent(state["contextual_question"])

    return {
        "analytics_result": result,
    }


# ============================================================
# FEEDBACK INTELLIGENCE AGENT NODE
# ============================================================

def feedback_node(state: ProductPilotState):
    """Execute the Feedback Agent using conversation context."""

    result = feedback_agent(state["contextual_question"])

    return {
        "feedback_result": result,
    }


# ============================================================
# PRODUCT STRATEGY AGENT NODE
# ============================================================

def strategy_node(state: ProductPilotState):
    """Synthesize quantitative and qualitative evidence."""

    result = product_strategy_agent(
        question=state["contextual_question"],
        analytics_result=state.get("analytics_result"),
        feedback_result=state.get("feedback_result"),
    )

    return {
        "strategy_result": result,
    }


# ============================================================
# HUMAN APPROVAL NODE
# ============================================================

def approval_node(state: ProductPilotState):
    """Request human approval for the AI-generated strategy."""

    strategy = state.get("strategy_result")

    if not strategy:
        return {
            "approval_result": {
                "approved": False,
                "decision": "no_strategy",
                "message": "No strategy recommendation was generated.",
            }
        }

    approval_result = request_human_approval(strategy)

    return {
        "approval_result": approval_result,
    }


# ============================================================
# ROUTING LOGIC
# ============================================================

def route_after_supervisor(state: ProductPilotState):
    """Route based on the Supervisor's decision."""

    route = state.get("route")

    if route == "analytics":
        return "analytics"

    elif route == "feedback":
        return "feedback"

    elif route == "both":
        return "analytics"

    return END


def route_after_analytics(state: ProductPilotState):
    """For combined queries, execute feedback after analytics."""

    if state.get("route") == "both":
        return "feedback"

    return "strategy"


# ============================================================
# BUILD LANGGRAPH WORKFLOW
# ============================================================

def build_workflow():
    """Create and compile the ProductPilot AI multi-agent graph."""

    graph = StateGraph(ProductPilotState)

    # Register nodes
    graph.add_node("supervisor", supervisor_node)
    graph.add_node("analytics", analytics_node)
    graph.add_node("feedback", feedback_node)
    graph.add_node("strategy", strategy_node)
    graph.add_node("approval", approval_node)

    # Set starting node
    graph.set_entry_point("supervisor")

    # Supervisor routing
    graph.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {
            "analytics": "analytics",
            "feedback": "feedback",
            END: END,
        },
    )

    # Analytics routing
    graph.add_conditional_edges(
        "analytics",
        route_after_analytics,
        {
            "feedback": "feedback",
            "strategy": "strategy",
        },
    )

    # Feedback proceeds to Strategy
    graph.add_edge("feedback", "strategy")

    # Strategy proceeds to Human Approval
    graph.add_edge("strategy", "approval")

    # Approval completes the workflow
    graph.add_edge("approval", END)

    return graph.compile()


# Compile workflow
productpilot_workflow = build_workflow()


# ============================================================
# CONVERSATION CONTEXT PREPARATION
# ============================================================

def prepare_contextual_question(
    question: str,
    conversation_context: ConversationContext,
) -> str:
    """Combine recent conversation history with the current question."""

    previous_context = conversation_context.format_context(limit=3)

    if not previous_context:
        return question

    return (
        "CONVERSATION HISTORY:\n"
        f"{previous_context}\n\n"
        "CURRENT USER QUESTION:\n"
        f"{question}\n\n"
        "Use the conversation history to understand references and follow-up "
        "questions. Focus your analysis on the current user question."
    )


# ============================================================
# RUN PRODUCTPILOT AI
# ============================================================

def run_productpilot(
    question: str,
    conversation_context: Optional[ConversationContext] = None,
):
    """Execute ProductPilot AI with conversation context."""

    # Create context if none was provided
    if conversation_context is None:
        conversation_context = ConversationContext()

    # Prepare question using previous conversation history
    contextual_question = prepare_contextual_question(
        question=question,
        conversation_context=conversation_context,
    )

    # Initial graph state
    initial_state: ProductPilotState = {
        "question": question,
        "contextual_question": contextual_question,
        "route": None,
        "analytics_result": None,
        "feedback_result": None,
        "strategy_result": None,
        "approval_result": None,
        "error": None,
    }

    # Execute workflow
    result = productpilot_workflow.invoke(initial_state)

    # Store completed interaction in conversation history
    conversation_context.add_interaction(
        question=question,
        result={
            "analytics_result": result.get("analytics_result"),
            "feedback_result": result.get("feedback_result"),
            "strategy_result": result.get("strategy_result"),
            "approval_result": result.get("approval_result"),
        },
    )

    # Return workflow result
    return result


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    context = ConversationContext()

    question = (
        "What delivery problems are customers experiencing, "
        "and what should the product team prioritize?"
    )

    print("\nPRODUCTPILOT AI - MULTI-AGENT WORKFLOW")
    print("=" * 60)

    result = run_productpilot(
        question=question,
        conversation_context=context,
    )

    print("\nWORKFLOW COMPLETED")
    print("=" * 60)

    print("\nSUPERVISOR ROUTE:")
    print(result.get("route"))

    if result.get("analytics_result"):
        print("\nANALYTICS RESULT:")
        print(result["analytics_result"])

    if result.get("feedback_result"):
        print("\nFEEDBACK RESULT:")
        print(result["feedback_result"])

    if result.get("strategy_result"):
        print("\nPRODUCT STRATEGY:")
        print(result["strategy_result"])

    if result.get("approval_result"):
        print("\nHUMAN APPROVAL RESULT:")
        print(result["approval_result"])

    print("\nCONVERSATION HISTORY:")
    print(context.get_history())