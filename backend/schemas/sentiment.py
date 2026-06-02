from pydantic import BaseModel
from typing import List, Dict, Any

class SentimentAnalysisSchema(BaseModel):
    text: str
    sentiment_label: str
    sentiment_score: float
    confidence: float

class EmotionBreakdownSchema(BaseModel):
    joy: float
    sadness: float
    anger: float
    fear: float
    surprise: float
    disgust: float
    neutral: float

class NLPAnalysisSchema(BaseModel):
    cleaned_text: str
    keywords: List[str]
    entities: List[Dict[str, str]]
    risk_flags: List[str]
    themes: Dict[str, List[str]]
    key_sentences: List[tuple] = []
