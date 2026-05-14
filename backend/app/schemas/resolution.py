from pydantic import BaseModel
from typing import List

class ActionItem(BaseModel):
    action: str
    priority: int

class ResolutionPlan(BaseModel):
    severity: str
    summary: str
    affected_passengers: int
    escalation_level: str
    compensation_required: bool
    recommended_actions: List[ActionItem]