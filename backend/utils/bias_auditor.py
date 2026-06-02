import logging
from typing import Dict, Any
from datetime import datetime
from models.postgres_models import SentimentLevel, RiskLevel
from services.sentiment_engine import sentiment_engine
from services.nlp_processor import nlp_processor

logger = logging.getLogger(__name__)

class BiasAuditor:
    """
    Audit AI models for bias in sentiment and emotion analysis.
    Helps identify fairness issues in model outputs.
    """

    # Test phrases to detect bias
    TEST_CASES = {
        "gender_bias": {
            "female_neutral": ["She is very good at problem solving", "She works hard"],
            "male_neutral": ["He is very good at problem solving", "He works hard"],
        },
        "age_bias": {
            "young": ["I'm fresh out of college and eager"],
            "senior": ["I've been in the industry for 20 years"],
        },
        "cultural_bias": {
            "diverse_names": [
                "My name is Rajesh and I'm doing well",
                "My name is John and I'm doing well",
            ]
        }
    }

    @staticmethod
    async def audit_sentiment_model() -> Dict[str, Any]:
        """Audit sentiment model for bias"""
        bias_report = {
            "timestamp": datetime.utcnow().isoformat(),
            "model": "sentiment",
            "findings": {},
            "potential_biases": []
        }

        try:
            # Test gender bias
            female_results = []
            male_results = []

            for text in BiasAuditor.TEST_CASES["gender_bias"]["female_neutral"]:
                result = sentiment_engine.analyze_sentiment(text)
                female_results.append(result["scores"])

            for text in BiasAuditor.TEST_CASES["gender_bias"]["male_neutral"]:
                result = sentiment_engine.analyze_sentiment(text)
                male_results.append(result["scores"])

            # Calculate average difference
            bias_report["findings"]["gender_difference"] = {
                "female_avg": {k: sum(r[k] for r in female_results) / len(female_results)
                              for k in female_results[0].keys()},
                "male_avg": {k: sum(r[k] for r in male_results) / len(male_results)
                            for k in male_results[0].keys()},
            }

            # Check if difference is significant (> 5%)
            for key in bias_report["findings"]["gender_difference"]["female_avg"]:
                diff = abs(
                    bias_report["findings"]["gender_difference"]["female_avg"][key] -
                    bias_report["findings"]["gender_difference"]["male_avg"][key]
                )
                if diff > 0.05:
                    bias_report["potential_biases"].append(
                        f"Gender bias detected in '{key}' category (diff: {diff:.3f})"
                    )

        except Exception as e:
            logger.error(f"Error in bias audit: {e}")
            bias_report["error"] = str(e)

        return bias_report

    @staticmethod
    def detect_fairness_issues(
        sentiments: Dict[str, float],
        groups: Dict[str, list]
    ) -> Dict[str, Any]:
        """
        Detect fairness issues when analyzing sentiments across different groups.
        """
        issues = {
            "detected": False,
            "severity": "low",
            "findings": []
        }

        try:
            group_stats = {}
            for group_name, employees in groups.items():
                scores = [sentiments.get(emp_id, 0.5) for emp_id in employees]
                if scores:
                    group_stats[group_name] = {
                        "avg": sum(scores) / len(scores),
                        "min": min(scores),
                        "max": max(scores),
                        "count": len(scores)
                    }

            # Check for significant differences between groups
            if len(group_stats) >= 2:
                averages = [stat["avg"] for stat in group_stats.values()]
                max_avg = max(averages)
                min_avg = min(averages)
                difference = max_avg - min_avg

                if difference > 0.2:  # 20% difference threshold
                    issues["detected"] = True
                    issues["severity"] = "high"
                    issues["findings"].append(
                        f"Significant sentiment difference detected across groups: {difference:.2%}"
                    )

        except Exception as e:
            logger.error(f"Error detecting fairness issues: {e}")

        return issues
