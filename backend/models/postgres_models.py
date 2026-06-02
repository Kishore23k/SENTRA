from sqlalchemy import (
    Column, String, Integer, Float, Boolean,
    DateTime, Text, ForeignKey, JSON, Enum as SAEnum
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from config.database import Base
import uuid
import enum

class SentimentLevel(str, enum.Enum):
    VERY_POSITIVE = "very_positive"
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    VERY_NEGATIVE = "very_negative"

class RiskLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Department(Base):
    __tablename__ = "departments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), unique=True, nullable=False)
    manager_email = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    employees = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    name = Column(String(200))
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"))
    role = Column(String(100))
    hire_date = Column(DateTime(timezone=True))
    is_active = Column(Boolean, default=True)

    # Health Score (0-100)
    current_health_score = Column(Float, default=50.0)
    risk_level = Column(SAEnum(RiskLevel), default=RiskLevel.LOW)
    last_survey_at = Column(DateTime(timezone=True))

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    department = relationship("Department", back_populates="employees")
    surveys = relationship("SurveyResponse", back_populates="employee")
    alerts = relationship("Alert", back_populates="employee")

class SurveyResponse(Base):
    __tablename__ = "survey_responses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    employee_id = Column(UUID(as_uuid=True), ForeignKey("employees.id"), nullable=True)
    form_id = Column(String(100))
    response_id = Column(String(100), unique=True)

    # Raw data reference
    mongo_document_id = Column(String(100))

    # Computed Scores
    overall_sentiment = Column(SAEnum(SentimentLevel))
    sentiment_score = Column(Float)
    health_score = Column(Float)

    # Emotion breakdown (percentages)
    joy = Column(Float, default=0.0)
    sadness = Column(Float, default=0.0)
    anger = Column(Float, default=0.0)
    fear = Column(Float, default=0.0)
    surprise = Column(Float, default=0.0)
    disgust = Column(Float, default=0.0)
    neutral = Column(Float, default=0.0)

    # NLP Insights
    key_themes = Column(JSON, default=list)
    risk_flags = Column(JSON, default=list)
    is_anonymous = Column(Boolean, default=True)
    processed_at = Column(DateTime(timezone=True), server_default=func.now())

    employee = relationship("Employee", back_populates="surveys")

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    employee_id = Column(UUID(as_uuid=True), ForeignKey("employees.id"), nullable=True)
    survey_response_id = Column(UUID(as_uuid=True), ForeignKey("survey_responses.id"))
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"), nullable=True)

    title = Column(String(255), nullable=False)
    description = Column(Text)
    risk_level = Column(SAEnum(RiskLevel), nullable=False)
    is_resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime(timezone=True))
    resolved_by = Column(String(255))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    employee = relationship("Employee", back_populates="alerts")

class DepartmentMetrics(Base):
    __tablename__ = "department_metrics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"))
    period_start = Column(DateTime(timezone=True))
    period_end = Column(DateTime(timezone=True))

    avg_sentiment_score = Column(Float)
    avg_health_score = Column(Float)
    response_count = Column(Integer, default=0)
    at_risk_count = Column(Integer, default=0)

    top_themes = Column(JSON, default=list)
    emotion_breakdown = Column(JSON, default=dict)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
