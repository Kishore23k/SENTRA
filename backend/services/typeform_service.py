import logging
import httpx
from typing import Dict, List, Optional
from datetime import datetime
from config.settings import settings

logger = logging.getLogger(__name__)

class TypeformService:
    """
    Service for integrating with Typeform API and webhooks.
    """

    def __init__(self):
        self.api_token = settings.TYPEFORM_API_TOKEN
        self.form_id = settings.TYPEFORM_FORM_ID
        self.webhook_secret = settings.TYPEFORM_WEBHOOK_SECRET
        self.base_url = "https://api.typeform.com"

    async def get_form_details(self) -> Dict:
        """Fetch form structure from Typeform"""
        if not self.api_token or not self.form_id:
            logger.warning("Typeform credentials not configured")
            return {}

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/forms/{self.form_id}",
                    headers={"Authorization": f"Bearer {self.api_token}"}
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Error fetching form details: {e}")
            return {}

    async def get_responses(self, limit: int = 100) -> List[Dict]:
        """Fetch responses from Typeform"""
        if not self.api_token or not self.form_id:
            logger.warning("Typeform credentials not configured")
            return []

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/forms/{self.form_id}/responses",
                    headers={"Authorization": f"Bearer {self.api_token}"},
                    params={"page_size": limit}
                )
                response.raise_for_status()
                data = response.json()
                return data.get("items", [])
        except Exception as e:
            logger.error(f"Error fetching responses: {e}")
            return []

    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """Verify Typeform webhook signature for security"""
        import hmac
        import hashlib

        if not self.webhook_secret:
            logger.warning("Webhook secret not configured, skipping verification")
            return True

        expected_signature = hmac.new(
            self.webhook_secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()

        return hmac.compare_digest(signature, expected_signature)

    def parse_webhook_response(self, webhook_data: Dict) -> Optional[Dict]:
        """Parse Typeform webhook payload into survey data"""
        try:
            event_data = webhook_data.get("form_response", {})
            if not event_data:
                return None

            # Extract answers
            answers = []
            for answer in event_data.get("answers", []):
                question_id = answer.get("field", {}).get("id")
                answer_type = answer.get("type")
                answer_value = answer.get(answer_type, "")

                answers.append({
                    "question_id": question_id,
                    "question_text": answer.get("field", {}).get("title", ""),
                    "answer_type": answer_type,
                    "answer_text": str(answer_value)
                })

            return {
                "form_id": event_data.get("form_id"),
                "response_id": event_data.get("response_id"),
                "submitted_at": event_data.get("submitted_at"),
                "answers": answers,
                "metadata": event_data.get("metadata", {}),
            }
        except Exception as e:
            logger.error(f"Error parsing webhook response: {e}")
            return None

# Singleton
typeform_service = TypeformService()
