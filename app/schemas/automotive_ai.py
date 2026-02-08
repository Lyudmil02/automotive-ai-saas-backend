from typing import List
from pydantic import BaseModel, Field


class AutomotiveAIResponse(BaseModel):
    summary: str = Field(..., description="Human-friendly explanation of the issue")
    severity: str = Field(..., description="low | medium | high")
    can_drive: bool = Field(..., description="Is it likely safe to drive short-term")
    possible_causes: List[str]
    recommendations: List[str]
    disclaimer: str
