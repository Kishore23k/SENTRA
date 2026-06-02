from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class EmployeeHealthSchema(BaseModel):
    id: str
    email: str
    name: str
    current_health_score: float
    risk_level: str
    last_survey_at: Optional[datetime]
    survey_count: int

class EmployeeDetailSchema(BaseModel):
    id: str
    email: str
    name: str
    role: Optional[str]
    department_id: str
    current_health_score: float
    risk_level: str
    last_survey_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    recent_surveys: List[dict] = []
    recent_alerts: List[dict] = []
