import logging
from typing import Dict, Any, Optional
from datetime import datetime
from config.database import get_redis
from models.postgres_models import SentimentLevel, RiskLevel
import json

logger = logging.getLogger(__name__)

class HelperFunctions:
    """Common utility functions"""

    @staticmethod
    def sentiment_to_level(score: float) -> SentimentLevel:
        """Convert sentiment score (-1 to 1) to SentimentLevel enum"""
        if score >= 0.5:
            return SentimentLevel.VERY_POSITIVE
        elif score >= 0.1:
            return SentimentLevel.POSITIVE
        elif score >= -0.1:
            return SentimentLevel.NEUTRAL
        elif score >= -0.5:
            return SentimentLevel.NEGATIVE
        else:
            return SentimentLevel.VERY_NEGATIVE

    @staticmethod
    def normalize_sentiment_score(score: float) -> float:
        """Normalize sentiment score to -1 to 1 range"""
        return max(-1.0, min(1.0, score))

    @staticmethod
    def calculate_emotion_dominance(emotions: Dict[str, float]) -> str:
        """Get dominant emotion from emotion scores"""
        if not emotions:
            return "neutral"
        return max(emotions, key=emotions.get)

    @staticmethod
    def format_datetime(dt: datetime) -> str:
        """Format datetime to ISO format"""
        if dt:
            return dt.isoformat()
        return None

    @staticmethod
    def combine_texts(*texts) -> str:
        """Combine multiple texts into one, filtering out None/empty"""
        combined = " ".join(str(t) for t in texts if t)
        return combined.strip()

    @staticmethod
    async def cache_set(
        key: str,
        value: Dict,
        ttl: int = 3600
    ) -> bool:
        """Cache a value in Redis"""
        try:
            redis = await get_redis()
            await redis.setex(key, ttl, json.dumps(value))
            return True
        except Exception as e:
            logger.error(f"Error setting cache: {e}")
            return False

    @staticmethod
    async def cache_get(key: str) -> Optional[Dict]:
        """Get value from Redis cache"""
        try:
            redis = await get_redis()
            value = await redis.get(key)
            if value:
                return json.loads(value)
        except Exception as e:
            logger.error(f"Error getting cache: {e}")
        return None

    @staticmethod
    async def cache_delete(key: str) -> bool:
        """Delete value from Redis cache"""
        try:
            redis = await get_redis()
            await redis.delete(key)
            return True
        except Exception as e:
            logger.error(f"Error deleting cache: {e}")
            return False

    @staticmethod
    def generate_alert_message(
        risk_level: str,
        risk_flags: list,
        health_score: float
    ) -> str:
        """Generate human-readable alert message"""
        messages = {
            "critical": f"🚨 CRITICAL: Health score {health_score:.1f}/100",
            "high": f"⚠️ HIGH RISK: Health score {health_score:.1f}/100",
            "medium": f"⚡ MEDIUM RISK: Health score {health_score:.1f}/100",
            "low": f"✅ LOW RISK: Health score {health_score:.1f}/100"
        }

        base_msg = messages.get(risk_level, "Alert triggered")
        if risk_flags:
            flags_str = ", ".join(risk_flags)
            return f"{base_msg} - Issues: {flags_str}"
        return base_msg
