from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
from models.postgres_models import SurveyResponse, Employee, Alert
from models.mongo_models import RawSurveyText
from schemas.survey import SurveyCreateSchema
from config.database import get_db, MongoDB
from config.celery_config import celery_app
from services.typeform_service import typeform_service
from services.sentiment_engine import sentiment_engine
from services.nlp_processor import nlp_processor
from services.alert_service import AlertService
from utils.helpers import HelperFunctions
import logging
import json
from bson import ObjectId

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/webhooks", tags=["webhooks"])

# ─── CELERY TASKS ────────────────────────────────────────────────────────────
@celery_app.task(name="process_survey_response")
def process_survey_response_task(survey_data: dict):
    """
    Async task to process survey response:
    1. Extract text from survey
    2. Run NLP analysis
    3. Calculate sentiment and emotions
    4. Compute health score
    5. Generate alerts
    """
    import asyncio
    from config.settings import get_settings

    async def _process():
        settings = get_settings()
        db_session = None
        try:
            # Simulate async operations for this task
            all_texts = " ".join(
                answer.get("answer_text", "")
                for answer in survey_data.get("answers", [])
            )

            if not all_texts.strip():
                logger.warning(f"No text content in survey {survey_data.get('response_id')}")
                return

            # NLP Processing
            nlp_result = nlp_processor.process_full(all_texts)

            # Sentiment Analysis
            sentiment_result = sentiment_engine.analyze_sentiment(all_texts)
            emotions = sentiment_engine.analyze_emotions(all_texts)

            # Calculate health score
            health_score = sentiment_engine.calculate_health_score(
                sentiment_result["score"],
                emotions,
                nlp_result["risk_flags"]
            )

            # Determine risk level
            risk_level = sentiment_engine.map_health_to_risk_level(health_score)

            return {
                "status": "processed",
                "nlp_result": nlp_result,
                "sentiment": sentiment_result,
                "emotions": emotions,
                "health_score": health_score,
                "risk_level": risk_level
            }

        except Exception as e:
            logger.error(f"Error processing survey: {e}")
            return {"status": "error", "error": str(e)}

    try:
        result = asyncio.run(_process())
        return result
    except Exception as e:
        logger.error(f"Error in celery task: {e}")
        return {"status": "error", "error": str(e)}

# ─── WEBHOOK ENDPOINTS ────────────────────────────────────────────────────────
@router.post("/typeform")
async def typeform_webhook(
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """
    Receive survey responses from Typeform webhook.
    Triggers async processing pipeline.
    """
    try:
        # Get raw body for signature verification
        body = await request.body()
        signature = request.headers.get("Typeform-Signature", "")

        # Verify signature
        if not typeform_service.verify_webhook_signature(body, signature):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid webhook signature"
            )

        # Parse payload
        payload = await request.json()
        survey_data = typeform_service.parse_webhook_response(payload)

        if not survey_data:
            return {"status": "skipped", "reason": "No valid survey data"}

        # Store raw data in MongoDB
        mongo_db = MongoDB.get_collection("raw_surveys")
        mongo_result = await mongo_db.insert_one({
            "response_id": survey_data["response_id"],
            "form_id": survey_data["form_id"],
            "submitted_at": datetime.fromisoformat(survey_data["submitted_at"]),
            "answers": survey_data["answers"],
            "metadata": survey_data.get("metadata", {}),
            "created_at": datetime.utcnow(),
            "processing_status": "queued"
        })

        # Trigger async processing
        task = process_survey_response_task.delay(survey_data)

        logger.info(f"Survey {survey_data['response_id']} queued for processing")

        return {
            "status": "received",
            "response_id": survey_data["response_id"],
            "task_id": task.id,
            "mongo_id": str(mongo_result.inserted_id)
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing typeform webhook: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/survey/process")
async def process_survey(
    survey: SurveyCreateSchema,
    db: AsyncSession = Depends(get_db)
):
    """
    Manual endpoint to process a survey response.
    Combines text from all answers and runs analysis.
    """
    try:
        # Combine all answer texts
        all_texts = HelperFunctions.combine_texts(
            *[answer.answer_text for answer in survey.answers]
        )

        # Run NLP pipeline
        nlp_result = nlp_processor.process_full(all_texts)

        # Sentiment analysis
        sentiment_result = sentiment_engine.analyze_sentiment(all_texts)
        emotions = sentiment_engine.analyze_emotions(all_texts)

        # Calculate health score
        health_score = sentiment_engine.calculate_health_score(
            sentiment_result["score"],
            emotions,
            nlp_result["risk_flags"]
        )

        # Map to sentiment level
        sentiment_level = HelperFunctions.sentiment_to_level(sentiment_result["score"])

        # Find or create employee
        employee = None
        if survey.employee_email:
            result = await db.execute(
                select(Employee).filter(Employee.email == survey.employee_email)
            )
            employee = result.scalar_one_or_none()

        # Create survey response record
        survey_response = SurveyResponse(
            employee_id=employee.id if employee else None,
            form_id=survey.form_id,
            response_id=survey.response_id,
            overall_sentiment=sentiment_level,
            sentiment_score=sentiment_result["score"],
            health_score=health_score,
            joy=emotions.get("joy", 0),
            sadness=emotions.get("sadness", 0),
            anger=emotions.get("anger", 0),
            fear=emotions.get("fear", 0),
            surprise=emotions.get("surprise", 0),
            disgust=emotions.get("disgust", 0),
            neutral=emotions.get("neutral", 0),
            key_themes=nlp_result["themes"].get("positive", []) + nlp_result["themes"].get("negative", []),
            risk_flags=nlp_result["risk_flags"],
        )

        db.add(survey_response)

        # Update employee health score if found
        if employee:
            employee.current_health_score = health_score
            employee.risk_level = sentiment_engine.map_health_to_risk_level(health_score)
            employee.last_survey_at = datetime.utcnow()

        await db.commit()

        # Create alerts
        await AlertService.create_alerts_from_survey(
            db,
            str(survey_response.id),
            str(employee.id) if employee else None,
            nlp_result["risk_flags"],
            health_score,
            str(employee.department_id) if employee else None
        )

        return {
            "status": "processed",
            "survey_id": str(survey_response.id),
            "health_score": health_score,
            "risk_level": sentiment_engine.map_health_to_risk_level(health_score),
            "sentiment": sentiment_level,
            "emotion": {
                "joy": emotions.get("joy", 0),
                "sadness": emotions.get("sadness", 0),
                "anger": emotions.get("anger", 0),
            },
            "flags": nlp_result["risk_flags"]
        }

    except Exception as e:
        logger.error(f"Error processing survey: {e}")
        await db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/task/{task_id}")
async def get_task_status(task_id: str):
    """Get async task status"""
    try:
        task = celery_app.AsyncResult(task_id)
        return {
            "task_id": task_id,
            "status": task.status,
            "result": task.result if task.ready() else None
        }
    except Exception as e:
        logger.error(f"Error getting task status: {e}")
        raise HTTPException(status_code=400, detail=str(e))
