import logging
import torch
from typing import Dict, List, Tuple
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from config.settings import settings

logger = logging.getLogger(__name__)

class SentimentEngine:
    def __init__(self):
        self.sentiment_model = None
        self.sentiment_tokenizer = None
        self.emotion_model = None
        self.emotion_tokenizer = None
        self._load_models()

    def _load_models(self):
        """Load sentiment and emotion models from HuggingFace"""
        try:
            logger.info("Loading sentiment model...")
            self.sentiment_tokenizer = AutoTokenizer.from_pretrained(
                settings.HF_MODEL_NAME
            )
            self.sentiment_model = AutoModelForSequenceClassification.from_pretrained(
                settings.HF_MODEL_NAME
            )

            logger.info("Loading emotion model...")
            self.emotion_tokenizer = AutoTokenizer.from_pretrained(
                settings.HF_EMOTION_MODEL
            )
            self.emotion_model = AutoModelForSequenceClassification.from_pretrained(
                settings.HF_EMOTION_MODEL
            )

            # Move to GPU if available
            if torch.cuda.is_available():
                self.sentiment_model = self.sentiment_model.cuda()
                self.emotion_model = self.emotion_model.cuda()
                logger.info("✅ Models moved to GPU")

            logger.info("✅ Models loaded successfully")
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            raise

    def analyze_sentiment(self, text: str) -> Dict:
        """
        Analyze sentiment of text.
        Returns: {
            "label": "positive|neutral|negative",
            "score": float (-1.0 to 1.0),
            "scores": {positive, neutral, negative}
        }
        """
        try:
            inputs = self.sentiment_tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            )

            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}

            with torch.no_grad():
                outputs = self.sentiment_model(**inputs)
                scores = torch.nn.functional.softmax(outputs.logits, dim=-1)[0]

            # Get labels from model config
            id2label = self.sentiment_model.config.id2label
            label = id2label[torch.argmax(scores).item()]

            # Normalize score to -1 to 1 range
            score_map = {"negative": -1.0, "neutral": 0.0, "positive": 1.0}
            normalized_score = score_map.get(label, 0.0)

            return {
                "label": label,
                "score": normalized_score,
                "scores": {
                    id2label[i]: float(scores[i])
                    for i in range(len(scores))
                }
            }
        except Exception as e:
            logger.error(f"Error in sentiment analysis: {e}")
            return {
                "label": "neutral",
                "score": 0.0,
                "scores": {"positive": 0.33, "neutral": 0.34, "negative": 0.33}
            }

    def analyze_emotions(self, text: str) -> Dict[str, float]:
        """
        Analyze emotions in text.
        Returns: {joy, sadness, anger, fear, surprise, disgust, neutral}
        """
        try:
            inputs = self.emotion_tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512
            )

            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}

            with torch.no_grad():
                outputs = self.emotion_model(**inputs)
                scores = torch.nn.functional.softmax(outputs.logits, dim=-1)[0]

            id2label = self.emotion_model.config.id2label
            emotions = {
                id2label[i]: float(scores[i])
                for i in range(len(scores))
            }

            return emotions
        except Exception as e:
            logger.error(f"Error in emotion analysis: {e}")
            return {
                "joy": 0.14,
                "sadness": 0.14,
                "anger": 0.14,
                "fear": 0.14,
                "surprise": 0.14,
                "disgust": 0.14,
                "neutral": 0.20
            }

    def calculate_health_score(
        self,
        sentiment_score: float,
        emotions: Dict[str, float],
        risk_flags: List[str]
    ) -> float:
        """
        Calculate overall health score (0-100) based on multiple factors.
        """
        # Base score from sentiment (50 = neutral, 100 = very positive, 0 = very negative)
        base_score = 50 + (sentiment_score * 50)

        # Adjust for negative emotions
        negative_emotions = emotions.get("sadness", 0) + emotions.get("anger", 0) + emotions.get("fear", 0)
        emotion_adjustment = negative_emotions * (-30)

        # Adjust for positive emotions
        positive_emotions = emotions.get("joy", 0) + emotions.get("surprise", 0)
        positive_adjustment = positive_emotions * 15

        # Risk flags penalty
        risk_penalty = len(risk_flags) * (-5)

        health_score = base_score + emotion_adjustment + positive_adjustment + risk_penalty
        return max(0, min(100, health_score))

    def map_health_to_risk_level(self, health_score: float) -> str:
        """Map health score to risk level"""
        if health_score >= 75:
            return "low"
        elif health_score >= 50:
            return "medium"
        elif health_score >= 25:
            return "high"
        else:
            return "critical"

# Singleton
sentiment_engine = SentimentEngine()
