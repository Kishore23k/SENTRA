from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List, Optional
from datetime import datetime, timedelta
from models.postgres_models import SurveyResponse, Employee
from schemas.survey import SurveyResponseSchema
from config.database import get_db
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/surveys", tags=["surveys"])

@router.get("/", response_model=List[SurveyResponseSchema])
async def list_surveys(
    employee_id: Optional[str] = None,
    days: int = 30,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """List survey responses, optionally filtered by employee"""
    try:
        query = select(SurveyResponse)

        # Filter by date range
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(SurveyResponse.processed_at >= cutoff_date)

        if employee_id:
            query = query.filter(SurveyResponse.employee_id == employee_id)

        query = query.order_by(SurveyResponse.processed_at.desc()).offset(skip).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()
    except Exception as e:
        logger.error(f"Error listing surveys: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{survey_id}", response_model=SurveyResponseSchema)
async def get_survey(
    survey_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific survey response"""
    try:
        result = await db.execute(
            select(SurveyResponse).filter(SurveyResponse.id == survey_id)
        )
        survey = result.scalar_one_or_none()
        if not survey:
            raise HTTPException(status_code=404, detail="Survey not found")
        return survey
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting survey: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/employee/{employee_id}/recent")
async def get_employee_survey_history(
    employee_id: str,
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    """Get recent survey history for an employee"""
    try:
        result = await db.execute(
            select(SurveyResponse)
            .filter(SurveyResponse.employee_id == employee_id)
            .order_by(SurveyResponse.processed_at.desc())
            .limit(limit)
        )
        surveys = result.scalars().all()
        return {
            "employee_id": employee_id,
            "survey_count": len(surveys),
            "surveys": surveys,
            "health_trend": [s.health_score for s in reversed(surveys)]
        }
    except Exception as e:
        logger.error(f"Error getting survey history: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/stats/department/{department_id}")
async def get_department_survey_stats(
    department_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get survey statistics for a department"""
    try:
        # Get all surveys for department employees
        result = await db.execute(
            select(
                func.count(SurveyResponse.id).label("total_surveys"),
                func.avg(SurveyResponse.health_score).label("avg_health_score"),
                func.avg(SurveyResponse.sentiment_score).label("avg_sentiment_score"),
            )
            .select_from(SurveyResponse)
            .join(Employee)
            .filter(Employee.department_id == department_id)
        )
        row = result.first()

        return {
            "department_id": department_id,
            "total_surveys": row[0] or 0,
            "avg_health_score": round(row[1] or 0, 2),
            "avg_sentiment_score": round(row[2] or 0, 2),
        }
    except Exception as e:
        logger.error(f"Error getting department stats: {e}")
        raise HTTPException(status_code=400, detail=str(e))
