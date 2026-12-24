import json
from datetime import datetime, timezone
from pathlib import Path


LOG_FILE = Path(__file__).parent / "logs" / "execution_logs.json"


def log_execution(
    user_query: str,
    model_decision: str,
    tool_arguments: dict | None,
    validation_status: str,
    execution_status: str,
    final_response: dict
) -> None:
    """Append an execution record to the JSON log file."""

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    log_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_query": user_query,
        "model_decision": model_decision,
        "tool_arguments": tool_arguments,
        "validation_status": validation_status,
        "execution_status": execution_status,
        "final_response": final_response
    }

    # Load existing logs or start a new list
    if LOG_FILE.exists():
        try:
            with LOG_FILE.open("r", encoding="utf-8") as file:
                logs = json.load(file)

            if not isinstance(logs, list):
                logs = []

        except (json.JSONDecodeError, OSError):
            logs = []
    else:
        logs = []

    logs.append(log_entry)

    # Save all records in readable JSON format
    with LOG_FILE.open("w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4, ensure_ascii=False)