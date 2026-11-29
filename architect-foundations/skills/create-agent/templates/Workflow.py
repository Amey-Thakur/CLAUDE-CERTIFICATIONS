import os
import sys
import json
import anthropic

print("script started")

if not os.environ.get("ANTHROPIC_API_KEY"):
    print("ERROR: ANTHROPIC_API_KEY is not set")
    sys.exit(1)

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"

# Mock data
FAKE_DB = {
    "customers": {"C1": {"name": "Ana", "verified_pin": "1234"}},
    "orders": {"O9": {"customer": "C1", "total_cents": 4999, "status_code": 3}},
}
session = {"customer_verified": False}


# Tools
def verify_customer(customer_id, pin):
    c = FAKE_DB["customers"].get(customer_id)
    ok = bool(c and c["verified_pin"] == pin)
    session["customer_verified"] = ok
    return {"verified": ok}


def get_order(order_id):
    o = FAKE_DB["orders"].get(order_id)
    if o:
        return dict(o)
    return {"found": False}


def issue_refund(order_id, amount_cents):
    return {
        "refunded": True,
        "order_id": order_id,
        "amount_cents": int(amount_cents),
    }


TOOL_REGISTRY = {
    "verify_customer": verify_customer,
    "get_order": get_order,
    "issue_refund": issue_refund,
}


# Pre hooks
def refund_gate(tool_name, params):
    if tool_name == "issue_refund":
        if not session["customer_verified"]:
            return {"allowed": False, "reason": "customer not verified"}
        if int(params.get("amount_cents", 0)) > 10000:
            return {"allowed": False, "reason": "over 100 USD, needs human review"}
    return {"allowed": True}


PRE_TOOL_HOOKS = [refund_gate]


def apply_pre_tool_hooks(tool_name, tool_params):
    for hook in PRE_TOOL_HOOKS:
        decision = hook(tool_name, tool_params)
        if not decision.get("allowed", True):
            return decision
    return {"allowed": True}


# Post hooks
STATUS = {1: "pending", 2: "shipped", 3: "delivered"}


def normalize(tool_name, result):
    if tool_name == "get_order" and "status_code" in result:
        result = dict(result)
        code = result.pop("status_code")
        cents = result.pop("total_cents")
        result["status"] = STATUS.get(code, "unknown")
        result["total_usd"] = cents / 100
    return result


POST_TOOL_HOOKS = [normalize]


def apply_post_tool_hooks(tool_name, raw_result):
    result = raw_result
    for hook in POST_TOOL_HOOKS:
        result = hook(tool_name, result)
    return result


# Tool schemas
def make_schema(name, desc, props):
    properties = {}
    for key, typ in props.items():
        properties[key] = {"type": typ}
    return {
        "name": name,
        "description": desc,
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": list(props.keys()),
        },
    }


TOOLS = [
    make_schema(
        "verify_customer",
        "Verify identity. Call first. Returns {verified}.",
        {"customer_id": "string", "pin": "string"},
    ),
    make_schema(
        "get_order",
        "Fetch an order. Not for refunds. Returns status and total_usd.",
        {"order_id": "string"},
    ),
    make_schema(
        "issue_refund",
        "Refund an order. Only after verification. Amount in cents.",
        {"order_id": "string", "amount_cents": "integer"},
    ),
]
BY_NAME = {t["name"]: t for t in TOOLS}


# Tool call handler
def tool_error(tool_id, err):
    return {
        "type": "tool_result",
        "tool_use_id": tool_id,
        "is_error": True,
        "content": json.dumps(err),
    }


def handle_tool_call(tool_name, tool_id, tool_input):
    decision = apply_pre_tool_hooks(tool_name, tool_input)
    if not decision["allowed"]:
        print("  [HOOK] BLOCKED " + tool_name + ": " + str(decision.get("reason")))
        return tool_error(tool_id, decision)

    print("  [TOOL] " + tool_name + " " + str(tool_input))
    try:
        raw = TOOL_REGISTRY[tool_name](**tool_input)
        result = apply_post_tool_hooks(tool_name, raw)
        print("  [RESULT] " + json.dumps(result))
        return {
            "type": "tool_result",
            "tool_use_id": tool_id,
            "content": json.dumps(result),
        }
    except TimeoutError as e:
        return tool_error(tool_id, {
            "errorCategory": "transient", "isRetryable": True,
            "description": "Timeout: " + str(e), "retryAfterMs": 2000})
    except PermissionError as e:
        return tool_error(tool_id, {
            "errorCategory": "permission", "isRetryable": False,
            "description": "Access denied: " + str(e)})
    except ValueError as e:
        return tool_error(tool_id, {
            "errorCategory": "validation", "isRetryable": False,
            "description": "Invalid input: " + str(e)})
    except Exception as e:
        return tool_error(tool_id, {
            "errorCategory": "internal", "isRetryable": False,
            "description": "Unexpected error: " + str(e)})


# Agentic loop
def extract_text(content):
    parts = [b.text for b in content if getattr(b, "type", "") == "text"]
    text = "\n".join(parts)
    if text:
        return text
    return "(model returned no text)"


def run_agentic_loop(system_prompt, user_message, tools):
    messages = [{"role": "user", "content": user_message}]
    for _ in range(50):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=system_prompt,
            tools=tools,
            messages=messages,
        )
        print("  [LLM] stop_reason=" + str(response.stop_reason))

        if response.stop_reason == "end_turn":
            return extract_text(response.content)

        if response.stop_reason == "tool_use":
            messages.append({"role": "assistant", "content": response.content})
            results = []
            for block in response.content:
                if block.type == "tool_use":
                    results.append(handle_tool_call(block.name, block.id, block.input))
            messages.append({"role": "user", "content": results})
        else:
            return "Error: unexpected stop_reason " + str(response.stop_reason)
    return "Error: iteration limit reached"


# Subagent
def run_subagent(role, task_prompt, tools):
    print("\n  Subagent [" + role + "] starting")
    system_prompt = (
        "You are the " + role + " subagent. Be concise. "
        "Return factual results only. Do not make up data."
    )
    text = run_agentic_loop(system_prompt, task_prompt, tools)
    return {
        "subagent_role": role,
        "task": task_prompt[:100],
        "result": text,
        "status": "complete",
    }


# Coordinator
def coordinator(customer_id, pin, order_id):
    session["customer_verified"] = False

    f1 = run_subagent(
        "identity",
        "Verify customer " + customer_id + " with pin " + pin + ".",
        [BY_NAME["verify_customer"]],
    )
    print("verified:", session["customer_verified"])
    if not session["customer_verified"]:
        return "Stopped: verification failed. " + f1["result"]

    f2 = run_subagent(
        "order_lookup",
        "Get order " + order_id + " and report status and total.",
        [BY_NAME["get_order"]],
    )

    f3 = run_subagent(
        "refund",
        "Refund the full order " + order_id + " if status is delivered. "
        "Amount is in cents (total_usd * 100).\nPRIOR FINDING:\n"
        + json.dumps(f2, indent=2),
        [BY_NAME["issue_refund"]],
    )
    return f1["result"] + "\n" + f2["result"] + "\n" + f3["result"]


def main():
    try:
        output = coordinator("C1", "1234", "O9")
        print("\nFINAL OUTPUT:")
        print(output)
    except Exception as e:
        print("FATAL: " + type(e).__name__ + ": " + str(e))


main()