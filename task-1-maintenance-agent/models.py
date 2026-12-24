from typing import Literal
from pydantic import BaseModel, Field, field_validator


class MaintenanceResult(BaseModel):
    complaint: str = Field(min_length=1)
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]
    explanation: str

    @field_validator("complaint")
    @classmethod
    def complaint_must_not_be_blank(cls, value):
        if not value.strip():
            raise ValueError("Complaint cannot be empty or blank.")
        return value