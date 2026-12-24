import ollama

from schemas import TOOL_DEFINITIONS


MODEL_NAME = "llama3.2:3b"

SYSTEM_PROMPT = """
You are an industrial maintenance assistant with access to three tools.

IMPORTANT TOOL SELECTION RULES:

1. calculate_downtime:
Use only when the user asks to calculate downtime cost
and provides downtime hours and cost per hour.

2. estimate_repair_cost:
Use only when the user asks to calculate repair cost
using parts cost and labor cost.

3. generate_summary:
Use only when the user explicitly asks to summarize
or shorten an existing maintenance report.

Do not use generate_summary to answer general knowledge questions.

If no tool is required, answer the user's question normally
without calling a tool.

Never invent missing tool arguments.
"""


def request_tool_decision(user_query: str):
    """
    Ask the local Ollama model to choose a tool when appropriate.
    """

    query = user_query.lower().strip()

    # Avoid tool calls for general questions
    summary_keywords = ["summarize", "summary of", "shorten this report"]
    calculation_keywords = ["calculate", "calculation", "estimate", "cost"]

    has_summary_intent = any(
        keyword in query for keyword in summary_keywords
    )

    has_calculation_intent = any(
        keyword in query for keyword in calculation_keywords
    )

    # If the user isn't requesting a summary or calculation,
    # answer normally without exposing tools to the model.
    if not has_summary_intent and not has_calculation_intent:
        return ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an industrial maintenance assistant. "
                        "Answer the user's question clearly. "
                        "Do not call or execute tools."
                    )
                },
                {
                    "role": "user",
                    "content": user_query
                }
            ],
            options={"temperature": 0}
        ).message

    # Otherwise, allow the model to select the appropriate tool
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_query
            }
        ],
        tools=TOOL_DEFINITIONS,
        options={"temperature": 0}
    )

    return response.message