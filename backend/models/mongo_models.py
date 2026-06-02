from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from bson import ObjectId

class PyObjectId(str):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return str(v)

class RawSurveyText(BaseModel):
    """Stored in MongoDB - preserves all raw unstructured data"""
    id: Optional[PyObjectId] = Field(default=None, alias="_id")
    response_id: str
    form_id: str
    submitted_at: datetime
    employee_email: Optional[str] = None

    # Raw Q&A pairs
    answers: List[Dict[str, Any]] = []

    # NLP Processed
    cleaned_texts: List[str] = []
    tokens: List[List[str]] = []
    keywords: List[str] = []
    entities: List[Dict[str, str]] = []

    # Per-answer sentiment
    answer_sentiments: List[Dict[str, Any]] = []

    # Full AI analysis result
    ai_analysis: Dict[str, Any] = {}

    # Metadata
    processing_status: str = "pending"
    processing_error: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
