
import json
import ollama

from models import MaintenanceResult
from prompt import SYSTEM_PROMPT


def classify_complaint(complaint: str) -> MaintenanceResult:
    """
    Classify a maintenance complaint using a local Ollama model
    and validate the response using Pydantic.
    """

    if not complaint or not complaint.strip():
        raise ValueError("Maintenance complaint cannot be empty.")

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": complaint
            }
        ],
        format=MaintenanceResult.model_json_schema(),
        options={"temperature": 0}
    )

    result_text = response["message"]["content"]

    result_data = json.loads(result_text)

    result = MaintenanceResult.model_validate(result_data)

    return result
