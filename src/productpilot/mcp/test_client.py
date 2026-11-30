import asyncio
import sys

from mcp import Client, StdioServerParameters


async def main():
    print("\nPRODUCTPILOT AI - MCP STRATEGY TOOL TEST")
    print("=" * 50)

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "src.productpilot.mcp.server"],
    )

    async with Client(server_params) as client:
        tools_result = await client.list_tools()
        print(f"\nDiscovered {len(tools_result.tools)} MCP tools")

        # Step 1: Get analytics evidence
        print("\n[1/3] Running Analytics Tool...")
        analytics_result = await client.call_tool(
            "run_analytics",
            {
                "question": "How many feature requests are related to delivery?"
            },
        )

        analytics_data = analytics_result.structured_content

        # Step 2: Get customer feedback evidence
        print("\n[2/3] Running Feedback Tool...")
        feedback_result = await client.call_tool(
            "analyze_customer_feedback",
            {
                "question": "What problems are customers reporting about delivery?",
                "k": 5,
            },
        )

        feedback_data = feedback_result.structured_content

        # Step 3: Generate product strategy
        print("\n[3/3] Running Product Strategy Tool...")
        strategy_result = await client.call_tool(
            "generate_product_strategy",
            {
                "question": "How should ShopSphere improve its delivery experience?",
                "analytics_result": analytics_data,
                "feedback_result": feedback_data,
            },
        )

        print("\nPRODUCT STRATEGY RESPONSE:")
        print("=" * 50)
        print(strategy_result)

        print("\n" + "=" * 50)
        print("MCP STRATEGY TOOL TEST COMPLETED")


if __name__ == "__main__":
    asyncio.run(main())