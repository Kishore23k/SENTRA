from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

# Enums
class SentimentLevelSchema(str, Enum):
    VERY_POSITIVE = "very_positive"
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    VERY_NEGATIVE = "very_negative"

class RiskLevelSchema(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

# Survey Schemas
class SurveyAnswerSchema(BaseModel):
    question_id: str
    question_text: str
    answer_text: str
    answer_type: str = "text"

class SurveyCreateSchema(BaseModel):
    form_id: str
    response_id: str
    employee_email: Optional[str] = None
    answers: List[SurveyAnswerSchema]
    submitted_at: datetime

class SurveySentimentSchema(BaseModel):
    overall_sentiment: SentimentLevelSchema
    sentiment_score: float = Field(ge=-1.0, le=1.0)
    health_score: float = Field(ge=0.0, le=100.0)
    joy: float = Field(ge=0.0, le=1.0)
    sadness: float = Field(ge=0.0, le=1.0)
    anger: float = Field(ge=0.0, le=1.0)
    fear: float = Field(ge=0.0, le=1.0)
    surprise: float = Field(ge=0.0, le=1.0)
    disgust: float = Field(ge=0.0, le=1.0)
    neutral: float = Field(ge=0.0, le=1.0)
    key_themes: List[str] = []
    risk_flags: List[str] = []

class SurveyResponseSchema(BaseModel):
    id: str
    employee_id: Optional[str] = None
    form_id: str
    response_id: str
    overall_sentiment: SentimentLevelSchema
    sentiment_score: float
    health_score: float
    key_themes: List[str]
    risk_flags: List[str]
    processed_at: datetime

    class Config:
        from_attributes = True

# Employee Schemas
class EmployeeCreateSchema(BaseModel):
    email: EmailStr
    name: str
    department_id: str
    role: Optional[str] = None
    hire_date: Optional[datetime] = None

class EmployeeUpdateSchema(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None

class EmployeeSchema(BaseModel):
    id: str
    email: str
    name: str
    department_id: str
    role: Optional[str]
    current_health_score: float
    risk_level: RiskLevelSchema
    last_survey_at: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True

# Alert Schemas
class AlertCreateSchema(BaseModel):
    employee_id: Optional[str] = None
    survey_response_id: str
    department_id: Optional[str] = None
    title: str
    description: Optional[str] = None
    risk_level: RiskLevelSchema

class AlertUpdateSchema(BaseModel):
    is_resolved: Optional[bool] = None
    resolved_by: Optional[str] = None

class AlertSchema(BaseModel):
    id: str
    employee_id: Optional[str]
    title: str
    description: Optional[str]
    risk_level: RiskLevelSchema
    is_resolved: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Department Schemas
class DepartmentCreateSchema(BaseModel):
    name: str
    manager_email: Optional[str] = None

class DepartmentSchema(BaseModel):
    id: str
    name: str
    manager_email: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
