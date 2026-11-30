import sys
from pathlib import Path

# Make project root available for imports BEFORE importing project modules
PROJECT_ROOT = Path(__file__).resolve().parents[3]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.productpilot.agents.analytics_agent import analytics_agent
from src.productpilot.agents.feedback_agent import feedback_agent
from src.productpilot.agents.product_strategy_agent import product_strategy_agent
from src.productpilot.agents.supervisor import route_question

import streamlit as st
# Make project root available for imports
PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from src.productpilot.ui.analytics_data import (
    get_customer_analytics,
    get_event_analytics,
    get_feature_request_analytics,
    get_review_analytics,
    get_support_analytics,
)

from src.productpilot.rag.qa_chain import answer_product_question

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="ProductPilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #1f2937;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.brand {
    font-size: 28px;
    font-weight: 800;
    color: #8b5cf6;
    margin-bottom: 0;
}
.brand-sub {
    color: #9ca3af;
    font-size: 13px;
    margin-bottom: 30px;
}
.metric-card {
    background: linear-gradient(135deg, #151e32, #111827);
    border: 1px solid #263247;
    padding: 22px;
    border-radius: 15px;
}
.metric-label {
    color: #9ca3af;
    font-size: 14px;
}
.metric-value {
    font-size: 30px;
    font-weight: 700;
    color: #f9fafb;
    margin-top: 8px;
}
.metric-note {
    color: #8b5cf6;
    font-size: 13px;
    margin-top: 5px;
}
.info-card {
    background: #151e32;
    border: 1px solid #263247;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:

    st.markdown(
        '<div class="brand">🚀 ProductPilot AI</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="brand-sub">Product Intelligence Platform</div>',
        unsafe_allow_html=True,
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Overview",
            "📊 Product Analytics",
            "💬 Feedback Intelligence",
            "🤖 AI Product Strategy",
            "🧠 Product Assistant",
        ],
    )

    st.divider()

    st.markdown("### 🟢 System Status")

    st.caption("Analytics Engine")
    st.success("Ready")

    st.caption("AI Agents")
    st.success("Ready")

    st.caption("RAG Knowledge Base")
    st.success("Ready")

    st.divider()
    st.caption("Powered by LangChain • LangGraph • MCP")

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------
if page == "🏠 Overview":

    st.title("Product Intelligence Dashboard")

    st.markdown(
        "Welcome to **ShopSphere's ProductPilot AI** — "
        "your AI-powered product decision intelligence platform."
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Customers", "5,000", "Customer base"),
        ("Product Events", "50,000", "User interactions"),
        ("Customer Reviews", "10,000", "Voice of customer"),
        ("Support Tickets", "3,000", "Customer issues"),
    ]

    for col, metric in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{metric[0]}</div>
                    <div class="metric-value">{metric[1]}</div>
                    <div class="metric-note">{metric[2]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown("### 🎯 What ProductPilot AI Does")

        st.markdown("""
        <div class="info-card">
        <b>📊 Analytics Intelligence</b><br>
        Analyze product metrics, customer behavior and business performance.
        </div>

        <div class="info-card">
        <b>💬 Customer Feedback Intelligence</b><br>
        Search reviews and support tickets using AI-powered retrieval.
        </div>

        <div class="info-card">
        <b>🤖 Product Strategy</b><br>
        Convert quantitative and qualitative evidence into prioritized
        product recommendations.
        </div>

        <div class="info-card">
        <b>🧑 Human-in-the-Loop</b><br>
        Review and approve AI-generated recommendations before decisions.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### ⚡ AI Capabilities")

        st.markdown("""
        <div class="info-card">
        <h4>🧠 Multi-Agent Intelligence</h4>
        <p>Supervisor routes requests to specialized agents.</p>
        </div>

        <div class="info-card">
        <h4>🔎 RAG-Based Insights</h4>
        <p>Customer evidence is retrieved from the knowledge base.</p>
        </div>

        <div class="info-card">
        <h4>🔗 MCP Integration</h4>
        <p>Analytics, feedback and strategy tools are exposed through MCP.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚀 Start Exploring")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📊 Explore your product data")

    with col2:
        st.info("💬 Discover customer pain points")

    with col3:
        st.info("🤖 Generate product recommendations")

# --------------------------------------------------
# PRODUCT ANALYTICS
# --------------------------------------------------
elif page == "📊 Product Analytics":

    st.title("📊 Product Analytics")

    st.markdown(
        "Explore customer behavior, product usage, feedback, "
        "feature requests and support trends."
    )

    try:
        with st.spinner("Loading analytics from PostgreSQL..."):
            customer = get_customer_analytics()
            events = get_event_analytics()
            features = get_feature_request_analytics()
            reviews = get_review_analytics()
            support = get_support_analytics()

        # BUSINESS OVERVIEW
        st.markdown("### 📈 Business Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Customers", f"{customer['total_customers']:,}")
        c2.metric("Product Events", f"{events['total_events']:,}")
        c3.metric("Average Rating", f"{reviews['average_rating']} / 5")
        c4.metric("Feature Requests", f"{features['total_requests']:,}")

        st.divider()

        # CUSTOMER ANALYTICS
        st.markdown("### 👥 Customer Analytics")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Acquisition Channels")
            st.bar_chart(customer["acquisition_distribution"])

        with col2:
            st.markdown("#### Device Distribution")
            st.bar_chart(customer["device_distribution"])

        st.markdown("#### Monthly Customer Signups")
        st.line_chart(
            customer["monthly_signups"].set_index("month")["signups"]
        )

        st.markdown("#### Geographic Distribution")
        st.bar_chart(customer["country_distribution"])

        st.divider()

        # PRODUCT USAGE
        st.markdown("### ⚡ Product Usage Analytics")

        c1, c2, c3 = st.columns(3)

        c1.metric("Active Customers", f"{events['active_customers']:,}")
        c2.metric("Total Sessions", f"{events['total_sessions']:,}")
        c3.metric("Total Events", f"{events['total_events']:,}")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Event Type Distribution")
            st.bar_chart(events["event_distribution"])

        with col2:
            st.markdown("#### Events by Device")
            st.bar_chart(events["device_distribution"])

        st.divider()

        # FEATURE REQUESTS
        st.markdown("### 💡 Feature Request Intelligence")

        c1, c2 = st.columns(2)

        c1.metric("Total Requests", f"{features['total_requests']:,}")
        c2.metric(
            "Unique Requesting Customers",
            f"{features['unique_customers']:,}",
        )

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Most Requested Features")
            st.bar_chart(features["popular_features"])

        with col2:
            st.markdown("#### Customer Problem Themes")
            st.bar_chart(features["problem_themes"])

        st.markdown("#### Monthly Feature Requests")
        st.line_chart(
            features["monthly_requests"].set_index("month")["requests"]
        )

        st.divider()

        # REVIEWS
        st.markdown("### ⭐ Customer Review Analytics")

        positive_reviews = reviews["sentiment_distribution"].get("positive", 0)

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Reviews", f"{reviews['total_reviews']:,}")
        c2.metric("Average Rating", f"{reviews['average_rating']} / 5")
        c3.metric("Positive Reviews", f"{positive_reviews:,}")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Rating Distribution")
            st.bar_chart(reviews["rating_distribution"])

        with col2:
            st.markdown("#### Sentiment Distribution")
            st.bar_chart(reviews["sentiment_distribution"])

        st.markdown("#### Review Themes")
        st.bar_chart(reviews["review_themes"])

        st.markdown("#### Average Rating by Sentiment")
        st.bar_chart(reviews["rating_by_sentiment"])

        st.divider()

        # SUPPORT
        st.markdown("### 🎫 Support Analytics")

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Support Tickets", f"{support['total_tickets']:,}")
        c2.metric("Priority Categories", support["priority_distribution"].nunique())
        c3.metric("Problem Themes", support["problem_themes"].nunique())

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### Ticket Priority")
            st.bar_chart(support["priority_distribution"])

        with col2:
            st.markdown("#### Ticket Status")
            st.bar_chart(support["status_distribution"])

        st.markdown("#### Support Problem Themes")
        st.bar_chart(support["problem_themes"])

        st.markdown("#### Monthly Ticket Volume")
        st.line_chart(
            support["monthly_tickets"].set_index("month")["tickets"]
        )

        st.markdown("#### Priority vs Status")
        st.dataframe(support["priority_status"], use_container_width=True)

    except Exception as e:
        st.error("Analytics could not be loaded.")
        st.exception(e)

# --------------------------------------------------
# FEEDBACK INTELLIGENCE — RAG
# --------------------------------------------------
elif page == "💬 Feedback Intelligence":

    st.title("💬 Feedback Intelligence")

    st.markdown(
        "### 🔎 Explore the Voice of Your Customers"
    )

    st.markdown(
        "Ask questions about customer reviews, support tickets and feature requests. "
        "ProductPilot retrieves relevant customer feedback and uses AI to generate "
        "evidence-based insights."
    )

    st.divider()

    # Example questions
    st.markdown("### 💡 Try asking")

    examples = [
        "What are the biggest customer pain points?",
        "What improvements are customers requesting?",
        "What are customers complaining about most?",
        "What is the customer sentiment toward the product?",
    ]

    for example in examples:
        st.markdown(f"- {example}")

    st.divider()

    # User question
    question = st.text_area(
        "Ask your question",
        placeholder="For example: What are the biggest customer pain points?",
        height=100,
        key="feedback_question",
    )

    k = st.slider(
        "Number of feedback documents to retrieve",
        min_value=3,
        max_value=10,
        value=5,
    )

    if st.button("🔍 Analyze Customer Feedback", type="primary"):

        if not question.strip():
            st.warning("Please enter a question first.")

        else:
            with st.spinner("Searching customer feedback and generating insights..."):

                try:
                    result = answer_product_question(
                        question=question,
                        k=k,
                    )

                    st.markdown("---")
                    st.markdown("## 🧠 AI Analysis")

                    # Handle different possible output types
                    if isinstance(result, dict):

                        answer = (
                            result.get("answer")
                            or result.get("response")
                            or result.get("result")
                            or result.get("output")
                            or result
                        )

                        st.markdown(answer if isinstance(answer, str) else str(answer))

                    else:
                        st.markdown(str(result))

                except Exception as e:

                    st.error("Feedback analysis failed.")
                    st.exception(e)

# --------------------------------------------------
# AI PRODUCT STRATEGY
# --------------------------------------------------
elif page == "🤖 AI Product Strategy":

    st.title("🤖 AI Product Strategy")

    st.markdown(
        "Turn customer evidence and business analytics into "
        "prioritized product recommendations."
    )

    st.divider()

    question = st.text_area(
        "Describe the product problem you want to investigate",
        placeholder=(
            "Example: What delivery problems are customers experiencing "
            "and what should we prioritize?"
        ),
        height=120,
        key="strategy_question",
    )

    if st.button("🚀 Generate Product Strategy", type="primary"):

        if not question.strip():
            st.warning("Please enter a product question.")

        else:

            try:
                with st.spinner(
                    "Running Analytics Agent, Feedback Agent "
                    "and Product Strategy Agent..."
                ):

                    # 1. Analytics Agent
                    analytics_result = analytics_agent(question)

                    # 2. Feedback Agent
                    feedback_result = feedback_agent(
                        question,
                        k=5,
                    )

                    # 3. Product Strategy Agent
                    strategy_result = product_strategy_agent(
                        question,
                        analytics_result,
                        feedback_result,
                    )

                    # Store results for approval UI
                    st.session_state["strategy_result"] = strategy_result
                    st.session_state["strategy_question"] = question
                    st.session_state["strategy_approval"] = None

                st.success("Strategy successfully generated!")

            except Exception as e:
                st.error("Strategy generation failed.")
                st.exception(e)

    # --------------------------------------------------
    # DISPLAY STRATEGY RESULT
    # --------------------------------------------------
    if "strategy_result" in st.session_state:

        strategy = st.session_state["strategy_result"]

        # Convert Pydantic objects if needed
        if hasattr(strategy, "model_dump"):
            strategy = strategy.model_dump()

        elif hasattr(strategy, "dict"):
            strategy = strategy.dict()

        if isinstance(strategy, dict):

            st.divider()
            st.markdown("## 🧠 AI Product Strategy")

            # Problem
            if strategy.get("problem_statement"):
                st.markdown("### 🎯 Product Problem")
                st.write(strategy["problem_statement"])

            # Quantitative insights
            if strategy.get("quantitative_insights"):
                st.markdown("### 📊 Quantitative Insights")

                insights = strategy["quantitative_insights"]

                if isinstance(insights, list):
                    for item in insights:
                        st.markdown(f"- {item}")
                else:
                    st.write(insights)

            # Customer evidence
            if strategy.get("customer_evidence"):
                st.markdown("### 💬 Customer Evidence")

                evidence = strategy["customer_evidence"]

                if isinstance(evidence, list):
                    for item in evidence:
                        st.markdown(f"- {item}")
                else:
                    st.write(evidence)

            # Business implications
            if strategy.get("business_implications"):
                st.markdown("### 💼 Business Implications")

                implications = strategy["business_implications"]

                if isinstance(implications, list):
                    for item in implications:
                        st.markdown(f"- {item}")
                else:
                    st.write(implications)

            # Primary recommendation
            if strategy.get("primary_recommendation"):
                st.markdown("### 🚀 Primary Recommendation")
                st.info(strategy["primary_recommendation"])

            # Supporting actions
            if strategy.get("supporting_actions"):
                st.markdown("### 🔧 Supporting Actions")

                actions = strategy["supporting_actions"]

                if isinstance(actions, list):
                    for item in actions:
                        st.markdown(f"- {item}")
                else:
                    st.write(actions)

            # Priority
            if strategy.get("priority"):
                st.markdown("### 🔥 Priority")
                st.write(strategy["priority"])

            # Confidence
            if strategy.get("confidence"):
                st.markdown("### 🎯 Confidence")
                st.write(strategy["confidence"])

            # Limitations
            if strategy.get("limitations"):
                st.markdown("### ⚠️ Limitations")

                limitations = strategy["limitations"]

                if isinstance(limitations, list):
                    for item in limitations:
                        st.markdown(f"- {item}")
                else:
                    st.write(limitations)

            # Next steps
            if strategy.get("next_steps"):
                st.markdown("### 📌 Next Steps")

                next_steps = strategy["next_steps"]

                if isinstance(next_steps, list):
                    for item in next_steps:
                        st.markdown(f"- {item}")
                else:
                    st.write(next_steps)

            # --------------------------------------------------
            # HUMAN-IN-THE-LOOP APPROVAL
            # --------------------------------------------------
            st.divider()
            st.markdown("## 🧑 Human Approval")

            st.warning(
                "This recommendation requires human review before "
                "it is considered approved."
            )

            approval = st.session_state.get("strategy_approval")

            if approval == "approved":
                st.success("✅ Recommendation approved.")

            elif approval == "rejected":
                st.error("❌ Recommendation rejected.")

            else:

                col1, col2 = st.columns(2)

                with col1:
                    if st.button(
                        "✅ Approve Recommendation",
                        type="primary",
                        key="approve_strategy",
                    ):
                        st.session_state["strategy_approval"] = "approved"
                        st.rerun()

                with col2:
                    if st.button(
                        "❌ Reject Recommendation",
                        key="reject_strategy",
                    ):
                        st.session_state["strategy_approval"] = "rejected"
                        st.rerun()

        else:
            st.markdown("## 🧠 Strategy Output")
            st.write(strategy)

# --------------------------------------------------
# PRODUCT ASSISTANT
# --------------------------------------------------
elif page == "🧠 Product Assistant":

    st.title("🧠 Product Assistant")

    st.markdown(
        "Ask ShopSphere questions in natural language. "
        "ProductPilot routes your question to the appropriate agents "
        "and maintains conversation context."
    )

    if "product_assistant_messages" not in st.session_state:
        st.session_state.product_assistant_messages = []

    col1, col2 = st.columns([5, 1])

    with col2:
        if st.button("🗑️ Clear Chat"):
            st.session_state.product_assistant_messages = []
            st.rerun()

    with st.expander("💡 Try asking"):
        st.markdown("""
        - How many customers do we have?
        - Which acquisition channel performs best?
        - What are customers complaining about most?
        - What features are customers requesting?
        - What should our product team prioritize?
        - Why are customers unhappy?
        """)

    st.divider()

    # Display previous conversation
    for message in st.session_state.product_assistant_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask ProductPilot anything about ShopSphere..."
    )

    # --------------------------------------------------
    # RESULT FORMATTER
    # --------------------------------------------------
    def format_result(result):

        if hasattr(result, "model_dump"):
            result = result.model_dump()

        elif hasattr(result, "dict"):
            result = result.dict()

        if isinstance(result, dict):

            output = []

            for key, value in result.items():

                # Skip internal question/context fields
                if key in ["question", "sql", "explanation"]:
                    continue

                title = key.replace("_", " ").title()

                if isinstance(value, list):

                    output.append(f"### {title}")

                    for item in value:

                        if isinstance(item, dict):

                            if item.get("record_id"):
                                output.append(
                                    f"**Evidence: {item['record_id']}**"
                                )

                            if item.get("feedback"):
                                output.append(item["feedback"])

                            else:
                                output.append(
                                    format_result(item)
                                )

                        else:
                            output.append(f"- {item}")

                elif isinstance(value, dict):

                    output.append(f"### {title}")
                    output.append(format_result(value))

                else:

                    output.append(f"### {title}")
                    output.append(str(value))

            return "\n\n".join(output)

        elif isinstance(result, list):

            return "\n".join(
                f"- {item}" for item in result
            )

        return str(result)

        # --------------------------------------------------
    # PROCESS QUESTION
    # --------------------------------------------------
    if user_question:

        st.session_state.product_assistant_messages.append({
            "role": "user",
            "content": user_question,
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        # Build compact conversational context
        previous_user_questions = [
            message["content"]
            for message in st.session_state.product_assistant_messages[:-1]
            if message["role"] == "user"
        ]

        context = ""

        if previous_user_questions:
            context = (
                "Previous user questions:\n"
                + "\n".join(
                    f"- {q}"
                    for q in previous_user_questions[-3:]
                )
                + "\n\n"
            )

        contextual_question = (
            context
            + "Current question: "
            + user_question
        )

        # --------------------------------------------------
        # DETERMINISTIC INTENT DETECTION
        # --------------------------------------------------
        question_lower = user_question.lower()

        strategy_keywords = [
            "prioritize",
            "priority",
            "priorities",
            "recommend",
            "recommendation",
            "action plan",
            "roadmap",
            "what should",
            "should we",
            "what do you suggest",
            "based on the data",
            "based on analytics",
            "based on rice",
            "rice score",
            "business decision",
            "product strategy",
        ]

        feedback_keywords = [
            "complain",
            "complaints",
            "customer feedback",
            "customer sentiment",
            "pain point",
            "pain points",
            "review",
            "reviews",
            "what are customers saying",
        ]

        analytics_keywords = [
            "how many",
            "total",
            "count",
            "average",
            "highest",
            "lowest",
            "top",
            "trend",
            "trends",
            "revenue",
            "conversion",
            "metric",
            "metrics",
            "analytics",
            "data",
        ]

        # Strategy intent takes precedence
        if any(keyword in question_lower for keyword in strategy_keywords):
            route = "strategy"

        elif any(keyword in question_lower for keyword in feedback_keywords):
            route = "feedback"

        elif any(keyword in question_lower for keyword in analytics_keywords):
            route = "analytics"

        else:
            # Use Supervisor only when intent is not obvious
            route_decision = route_question(contextual_question)

            route = getattr(
                route_decision,
                "route",
                route_decision,
            )

            route = str(route).lower()

        # --------------------------------------------------
        # EXECUTE ROUTED AGENT
        # --------------------------------------------------
        with st.chat_message("assistant"):

            with st.spinner("ProductPilot is analyzing..."):

                try:

                    st.caption(f"🔀 Routed to: {route}")

                    # ANALYTICS
                    if "analytics" in route:

                        result = analytics_agent(user_question)

                        answer = format_result(result)

                    # FEEDBACK / RAG
                    elif "feedback" in route:

                        result = feedback_agent(
                            user_question,
                            k=5,
                        )

                        answer = format_result(result)

                    # STRATEGY
                    elif "strategy" in route:

                        analytics_result = analytics_agent(
                            user_question
                        )

                        feedback_result = feedback_agent(
                            user_question,
                            k=5,
                        )

                        strategy_result = product_strategy_agent(
                            user_question,
                            analytics_result,
                            feedback_result,
                        )

                        answer = format_result(strategy_result)

                    # GENERAL / COMBINED
                    else:

                        analytics_result = analytics_agent(
                            user_question
                        )

                        feedback_result = feedback_agent(
                            user_question,
                            k=5,
                        )

                        answer = (
                            "## 📊 Analytics Findings\n\n"
                            + format_result(analytics_result)
                            + "\n\n## 💬 Customer Feedback\n\n"
                            + format_result(feedback_result)
                        )

                    st.markdown(answer)

                except Exception as e:

                    answer = (
                        "I encountered an error while analyzing "
                        "your question.\n\n"
                        f"**Error:** {str(e)}"
                    )

                    st.error(answer)

        # Save response
        st.session_state.product_assistant_messages.append({
            "role": "assistant",
            "content": answer,
        })

        st.rerun()
