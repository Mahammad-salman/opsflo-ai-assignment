import json

from llm_handler import request_tool_decision
from executor import execute_tool
from logger import log_execution


def run_agent(user_query: str) -> dict:
    """Run the LLM tool-calling workflow."""

    print("\nAsking LLM to decide whether a tool is needed...")

    try:
        model_response = request_tool_decision(user_query)

    except Exception as error:
        final_response = {
            "success": False,
            "message": f"LLM request failed: {error}"
        }

        log_execution(
            user_query=user_query,
            model_decision="llm_error",
            tool_arguments=None,
            validation_status="not_performed",
            execution_status="failed",
            final_response=final_response
        )

        return final_response

    # Extract tool calls requested by the model
    tool_calls = model_response.tool_calls or []

    # Handle requests that do not require a tool
    if not tool_calls:
        final_response = {
            "success": True,
            "decision": "no_tool_needed",
            "message": model_response.content or
                       "No tool execution was requested."
        }

        log_execution(
            user_query=user_query,
            model_decision="no_tool_needed",
            tool_arguments=None,
            validation_status="not_required",
            execution_status="not_executed",
            final_response=final_response
        )

        return final_response

    # Execute the first requested tool call
    tool_call = tool_calls[0]
    tool_name = tool_call.function.name
    tool_arguments = tool_call.function.arguments

    print(f"LLM selected tool: {tool_name}")
    print(f"Arguments: {tool_arguments}")

    result = execute_tool(tool_name, tool_arguments)

    validation_status = (
        "passed" if result.get("success")
        else "failed_or_rejected"
    )

    execution_status = (
        "completed" if result.get("success")
        else "failed"
    )

    # Ask the LLM to explain the tool result in a user-friendly way
    try:
        import ollama

        follow_up = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an industrial maintenance assistant. "
                        "Explain the provided tool result clearly and accurately. "
                        "Do not change its numerical values or invent facts. "
                        "If execution failed, explain the error briefly."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Original request: {user_query}\n"
                        f"Tool result: {json.dumps(result)}\n"
                        "Provide a concise response."
                    )
                }
            ],
            options={"temperature": 0}
        )

        final_message = follow_up.message.content

    except Exception:
        final_message = (
            "Tool execution result: "
            + json.dumps(result, ensure_ascii=False)
        )

    final_response = {
        "success": result.get("success", False),
        "tool": tool_name,
        "tool_arguments": tool_arguments,
        "tool_result": result,
        "message": final_message
    }

    log_execution(
        user_query=user_query,
        model_decision=tool_name,
        tool_arguments=tool_arguments,
        validation_status=validation_status,
        execution_status=execution_status,
        final_response=final_response
    )

    return final_response


if __name__ == "__main__":
    print("=" * 55)
    print("OpsFlo - Intelligent Tool Calling Agent")
    print("=" * 55)

    while True:
        user_query = input(
            "\nEnter a maintenance request (or 'exit' to quit): "
        ).strip()

        if user_query.lower() in {"exit", "quit"}:
            print("Agent stopped.")
            break

        if not user_query:
            print("Please enter a request.")
            continue

        response = run_agent(user_query)

        print("\nFinal Structured Response:")
        print(json.dumps(response, indent=4, ensure_ascii=False))