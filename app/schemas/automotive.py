from typing import List, Optional
from pydantic import BaseModel


class AutoAnalyzeRequest(BaseModel):
    description: str
    obd_codes: Optional[List[str]] = None
    car_model: Optional[str] = None


class AutoAnalyzeResponse(BaseModel):
    analysis: str
    severity: str  # low | medium | high
    can_drive: bool
    recommendations: List[str]


class AutoHistoryItem(BaseModel):
    id: int
    description: str
    severity: str
    can_drive: bool
    created_at: str
