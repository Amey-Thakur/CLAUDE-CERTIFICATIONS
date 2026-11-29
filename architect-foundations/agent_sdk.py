# ─────────────────────────────────────────────────────────────
# agent.py rewritten with the Claude Agent SDK (ClaudeAgentOptions)
#
# The Messages API version (agent.py) makes you write the agentic loop by hand:
# call the API, check stop_reason, run tools, append messages, repeat.
# The Agent SDK runs that loop FOR you. You only supply:
#   1. tools     → @tool functions bundled into an in-process MCP server
#   2. options   → ClaudeAgentOptions (model, system prompt, tools, turn limit)
#   3. a prompt  → then read the messages the SDK streams back
# ─────────────────────────────────────────────────────────────

# ─────────────────────────────────────────────────────────────
# STEP 1: Install and import
# pip install claude-agent-sdk
# ─────────────────────────────────────────────────────────────
# pyright: reportMissingImports=false
try:
    from claude_agent_sdk import (
        AssistantMessage,
        ClaudeAgentOptions,
        ClaudeSDKClient,
        ResultMessage,
        TextBlock,
        ToolUseBlock,
        create_sdk_mcp_server,
        tool,
    )
except ImportError as exc:
    raise ImportError(
        "The 'claude-agent-sdk' package is required. Install it in the active "
        "Python environment with: python -m pip install claude-agent-sdk"
    ) from exc

import asyncio
import json

# ─────────────────────────────────────────────────────────────
# STEP 2: No client object to create
# The SDK reads ANTHROPIC_API_KEY from the environment automatically.
# Never hardcode the key here.
# ─────────────────────────────────────────────────────────────


# ─────────────────────────────────────────────────────────────
# Structured error helper
# Same four categories as agent.py, so Claude can decide: retry,
# self-correct, or escalate.
#   transient  → infrastructure hiccup; retryable after a delay
#   permission → access denied; escalate, don't retry
#   validation → bad params; model should self-correct before retrying
#   internal   → unexpected; surface to coordinator / human
# ─────────────────────────────────────────────────────────────
def tool_error(category: str, retryable: bool, description: str,
               retry_after_ms: int | None = None) -> dict:
    payload = {
        "errorCategory": category,
        "isRetryable":   retryable,
        "description":   description,
    }
    if retry_after_ms is not None:
        payload["retryAfterMs"] = retry_after_ms
    return {
        "content":  [{"type": "text", "text": json.dumps(payload)}],
        "is_error": True,   # SDK equivalent of tool_result.is_error
    }


# ─────────────────────────────────────────────────────────────
# STEP 3 + 4: Define AND implement your tools in one place
#
# @tool(name, description, input_schema)
#   name        — what Claude calls it
#   description — how Claude decides WHEN to use this tool
#   schema      — {"param": type} shorthand, or a full JSON Schema dict
#
# Claude still CANNOT call this directly — the SDK runs it for you when
# Claude requests it. This is a mock implementation.
# ─────────────────────────────────────────────────────────────
MOCK_ORDERS = {
    "4821": {"status": "shipped",    "eta": "March 30", "carrier": "FedEx"},
    "9910": {"status": "processing", "eta": "April 2",  "carrier": "UPS"},
    "0042": {"status": "delivered",  "eta": "March 25", "carrier": "DHL"},
}


@tool(
    "lookup_order",
    "Look up an order by its order ID. "
    "Returns current status, estimated delivery date, and carrier name. "
    "Use this when the customer asks where their order is or when it will arrive.",
    {"order_id": str},
)
async def lookup_order(args: dict) -> dict:
    order_id = args.get("order_id", "")
    try:
        if not order_id.isdigit():
            raise ValueError(f"order_id must be numeric, got {order_id!r}")

        # Mock database lookup
        if order_id in MOCK_ORDERS:
            result = MOCK_ORDERS[order_id]
        else:
            result = {"error": f"Order {order_id} not found"}
        return {"content": [{"type": "text", "text": json.dumps(result)}]}

    except TimeoutError as e:
        # ⚠️  Transient — safe to retry after a delay
        return tool_error("transient", True, f"Timeout calling lookup_order: {e}", 2000)
    except PermissionError as e:
        # 🔒 Permission — retrying won't help; escalate
        return tool_error("permission", False, f"Access denied for lookup_order: {e}")
    except ValueError as e:
        # ❌ Validation — model should self-correct, not retry
        return tool_error("validation", False, f"Invalid input for lookup_order: {e}")
    except Exception as e:
        # 💥 Internal — unexpected; surface to coordinator
        return tool_error("internal", False, f"Unexpected error in lookup_order: {e}")


# Bundle tools into an in-process MCP server.
# Tools are exposed to Claude as  mcp__<server name>__<tool name>
orders_server = create_sdk_mcp_server(
    name="orders",
    version="1.0.0",
    tools=[lookup_order],
)


# ─────────────────────────────────────────────────────────────
# STEP 5: Configure the agent with ClaudeAgentOptions
# This replaces the hand-written while loop in agent.py.
# ─────────────────────────────────────────────────────────────
options = ClaudeAgentOptions(
    model="claude-haiku-4-5",                        # Fast and cheap — good for learning
    system_prompt="You are a helpful customer support agent for order tracking.",
    mcp_servers={"orders": orders_server},
    allowed_tools=["mcp__orders__lookup_order"],     # pre-approve our tool only
    max_turns=50,                                    # safety valve (was MAX_ITERATIONS)
)


async def run_agent(user_message: str) -> str:
    """
    Send one message; the SDK runs the tool loop until Claude finishes.
    Returns the final text response.
    """
    async with ClaudeSDKClient(options=options) as client:
        await client.query(user_message)

        async for message in client.receive_response():
            # ── Observe progress (optional) ──────────────────
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, ToolUseBlock):
                        print(f"  → Calling tool: {block.name}({block.input})")
                    elif isinstance(block, TextBlock):
                        print(f"  … {block.text}")

            # ── EXIT CONDITION ───────────────────────────────
            # ResultMessage arrives once the loop ends — the SDK's
            # equivalent of stop_reason == "end_turn".
            # ─────────────────────────────────────────────────
            elif isinstance(message, ResultMessage):
                if message.subtype == "error_max_turns":
                    # Safety valve triggered — should never happen normally
                    return "Error: agent did not complete within the turn limit"
                return message.result or ""

    return ""


# ─────────────────────────────────────────────────────────────
# STEP 6: Run it
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Running agent...")
    answer = asyncio.run(run_agent("Where is my order #4821?"))
    print(f"\nFinal answer: {answer}")
