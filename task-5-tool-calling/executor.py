from pydantic import ValidationError

from functions import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)

from schemas import (
    DowntimeArguments,
    RepairCostArguments,
    SummaryArguments
)


# Allowlist of available tools, their functions, and validation schemas
TOOL_REGISTRY = {
    "calculate_downtime": {
        "function": calculate_downtime,
        "schema": DowntimeArguments
    },
    "estimate_repair_cost": {
        "function": estimate_repair_cost,
        "schema": RepairCostArguments
    },
    "generate_summary": {
        "function": generate_summary,
        "schema": SummaryArguments
    }
}


def execute_tool(tool_name: str, arguments: dict) -> dict:
    """Validate and safely execute an approved tool."""

    # Reject tools not present in our registry
    if tool_name not in TOOL_REGISTRY:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    tool = TOOL_REGISTRY[tool_name]

    # Validate the LLM-generated arguments before execution
    try:
        validated_arguments = tool["schema"].model_validate(arguments)

    except ValidationError as error:
        return {
            "success": False,
            "tool": tool_name,
            "error": "Argument validation failed",
            "details": error.errors()
        }

    # Execute only trusted Python functions
    try:
        result = tool["function"](**validated_arguments.model_dump())

        return {
            "success": True,
            "tool": tool_name,
            "result": result
        }

    except Exception as error:
        return {
            "success": False,
            "tool": tool_name,
            "error": str(error)
        }