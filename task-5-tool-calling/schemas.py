from pydantic import BaseModel, Field, ConfigDict


# Strict validation: reject unexpected arguments
class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


# Arguments for calculating downtime cost
class DowntimeArguments(StrictModel):
    hours: float = Field(ge=0, description="Downtime duration in hours")
    cost_per_hour: float = Field(ge=0, description="Cost per downtime hour")


# Arguments for estimating repair cost
class RepairCostArguments(StrictModel):
    parts_cost: float = Field(ge=0, description="Total cost of repair parts")
    labor_cost: float = Field(ge=0, description="Total labor cost")


# Arguments for generating a maintenance report summary
class SummaryArguments(StrictModel):
    report_text: str = Field(min_length=1, description="Maintenance report text")


# Tool definitions provided to the LLM
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "calculate_downtime",
            "description": "Calculate total downtime cost using downtime hours and cost per hour.",
            "parameters": {
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "number",
                        "description": "Downtime duration in hours"
                    },
                    "cost_per_hour": {
                        "type": "number",
                        "description": "Cost per downtime hour"
                    }
                },
                "required": ["hours", "cost_per_hour"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "estimate_repair_cost",
            "description": "Estimate total repair cost by adding parts cost and labor cost.",
            "parameters": {
                "type": "object",
                "properties": {
                    "parts_cost": {
                        "type": "number",
                        "description": "Total cost of repair parts"
                    },
                    "labor_cost": {
                        "type": "number",
                        "description": "Total labor cost"
                    }
                },
                "required": ["parts_cost", "labor_cost"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "generate_summary",
            "description": "Generate a concise summary of a maintenance report.",
            "parameters": {
                "type": "object",
                "properties": {
                    "report_text": {
                        "type": "string",
                        "description": "Maintenance report text"
                    }
                },
                "required": ["report_text"]
            }
        }
    }
]