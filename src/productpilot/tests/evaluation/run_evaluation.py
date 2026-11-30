# ============================================================
# ProductPilot AI - Evaluation Runner
# ============================================================

import sys
from pathlib import Path

# ------------------------------------------------------------
# Set up project paths
# ------------------------------------------------------------

CURRENT_FILE = Path(__file__).resolve()

# evaluation -> tests -> productpilot -> src -> project root
PROJECT_ROOT = CURRENT_FILE.parents[4]
SRC_PATH = PROJECT_ROOT / "src"

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(SRC_PATH))

# ------------------------------------------------------------
# Import ProductPilot agents
# ------------------------------------------------------------

from productpilot.agents.analytics_agent import analytics_agent
from productpilot.agents.feedback_agent import feedback_agent
from productpilot.agents.product_strategy_agent import product_strategy_agent
from productpilot.agents.supervisor import route_question


# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------

def normalize_route(result):
    route = getattr(result, "route", result)
    return str(route).lower()


def check(condition, test_name, details=""):

    if condition:
        print(f"✅ PASS: {test_name}")
        return 1, 0

    print(f"❌ FAIL: {test_name}")

    if details:
        print(f"   Details: {details}")

    return 0, 1


# ------------------------------------------------------------
# Evaluation
# ------------------------------------------------------------

def run_evaluation():

    print("\n" + "=" * 60)
    print("       PRODUCTPILOT AI - EVALUATION")
    print("=" * 60)

    passed = 0
    failed = 0

    # --------------------------------------------------------
    # TEST 1 - Analytics Agent
    # --------------------------------------------------------

    print("\n[1] ANALYTICS AGENT")

    try:

        question = "How many customers do we have?"
        result = analytics_agent(question)

        result_text = str(result)

        p, f = check(
            "5000" in result_text,
            "Customer count is 5000",
            result_text
        )

        passed += p
        failed += f

    except Exception as e:

        print(f"❌ FAIL: Analytics Agent - {e}")
        failed += 1

    # --------------------------------------------------------
    # TEST 2 - Feedback Agent
    # --------------------------------------------------------

    print("\n[2] FEEDBACK AGENT")

    try:

        question = "What are customers complaining about most?"
        result = feedback_agent(question, k=5)

        result_text = str(result).lower()

        p, f = check(
            "delivery" in result_text,
            "Feedback identifies delivery-related complaints",
            result_text
        )

        passed += p
        failed += f

    except Exception as e:

        print(f"❌ FAIL: Feedback Agent - {e}")
        failed += 1

    # --------------------------------------------------------
    # TEST 3 - Strategy Agent
    # --------------------------------------------------------

    print("\n[3] STRATEGY AGENT")

    try:

        question = (
            "Considering quantitative RICE scores and customer "
            "complaints, what should we prioritize?"
        )

        analytics_result = analytics_agent(question)
        feedback_result = feedback_agent(question, k=5)

        strategy_result = product_strategy_agent(
            question,
            analytics_result,
            feedback_result
        )

        result_text = str(strategy_result).lower()

        p, f = check(
            "delivery fee estimator" in result_text,
            "Strategy identifies Delivery Fee Estimator",
            result_text
        )

        passed += p
        failed += f

    except Exception as e:

        print(f"❌ FAIL: Strategy Agent - {e}")
        failed += 1

    # --------------------------------------------------------
    # TEST 4 - Supervisor Routing
    # --------------------------------------------------------

    print("\n[4] SUPERVISOR ROUTING")

    routing_tests = [
        (
            "How many customers do we have?",
            "analytics"
        ),
        (
            "What are customers complaining about?",
            "feedback"
        ),
        (
            "What should we prioritize based on the data?",
            "strategy"
        ),
    ]

    for question, expected_route in routing_tests:

        try:

            result = route_question(question)
            actual_route = normalize_route(result)

            p, f = check(
                expected_route in actual_route,
                f"Route '{question}' -> {expected_route}",
                f"Expected: {expected_route}, Got: {actual_route}"
            )

            passed += p
            failed += f

        except Exception as e:

            print(f"❌ FAIL: Routing - {e}")
            failed += 1

    # --------------------------------------------------------
    # FINAL SUMMARY
    # --------------------------------------------------------

    total = passed + failed

    print("\n" + "=" * 60)
    print("                 RESULTS")
    print("=" * 60)

    print(f"Total Tests : {total}")
    print(f"Passed     : {passed}")
    print(f"Failed     : {failed}")

    if total > 0:
        print(f"Pass Rate  : {(passed / total) * 100:.1f}%")

    print("=" * 60)


# ------------------------------------------------------------
# Run
# ------------------------------------------------------------

if __name__ == "__main__":
    run_evaluation()