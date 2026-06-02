from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, func
from typing import List, Optional
from models.postgres_models import Alert, Employee, Department, RiskLevel
from schemas.survey import AlertSchema
from services.alert_service import AlertService
from config.database import get_db
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/alerts", tags=["alerts"])

@router.get("/", response_model=List[AlertSchema])
async def list_alerts(
    department_id: Optional[str] = None,
    is_resolved: Optional[bool] = False,
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db)
):
    """List alerts with filtering options"""
    try:
        query = select(Alert)

        if is_resolved is not None:
            query = query.filter(Alert.is_resolved == is_resolved)

        if department_id:
            query = query.filter(Alert.department_id == department_id)

        query = query.order_by(desc(Alert.created_at)).offset(skip).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()
    except Exception as e:
        logger.error(f"Error listing alerts: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{alert_id}", response_model=AlertSchema)
async def get_alert(
    alert_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get specific alert"""
    try:
        result = await db.execute(
            select(Alert).filter(Alert.id == alert_id)
        )
        alert = result.scalar_one_or_none()
        if not alert:
            raise HTTPException(status_code=404, detail="Alert not found")
        return alert
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting alert: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{alert_id}/resolve")
async def resolve_alert(
    alert_id: str,
    resolved_by: str,
    db: AsyncSession = Depends(get_db)
):
    """Mark alert as resolved"""
    try:
        alert = await AlertService.resolve_alert(db, alert_id, resolved_by)
        if not alert:
            raise HTTPException(status_code=404, detail="Alert not found")
        return {"message": "Alert resolved", "alert_id": alert_id}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error resolving alert: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/department/{department_id}/summary")
async def get_department_alert_summary(
    department_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get alert summary for department"""
    try:
        result = await db.execute(
            select(
                func.count(Alert.id).label("total"),
                func.sum(
                    func.cast(Alert.is_resolved == False, lambda: 1)
                ).label("pending"),
                Alert.risk_level
            )
            .filter(Alert.department_id == department_id)
            .group_by(Alert.risk_level)
        )

        alerts_by_level = {}
        total = 0
        pending = 0

        for row in result:
            level_count = row[0] or 0
            level_pending = row[1] or 0
            level = str(row[2]) if row[2] else "unknown"
            alerts_by_level[level] = level_count
            total += level_count
            pending += level_pending

        return {
            "department_id": department_id,
            "total_alerts": total,
            "pending_alerts": pending,
            "by_risk_level": alerts_by_level
        }
    except Exception as e:
        logger.error(f"Error getting alert summary: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/at-risk/employees")
async def get_at_risk_employees(
    department_id: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Get list of at-risk employees"""
    try:
        employees = await AlertService.get_at_risk_employees(db, department_id)
        return {
            "count": len(employees),
            "employees": [
                {
                    "id": str(emp.id),
                    "name": emp.name,
                    "email": emp.email,
                    "health_score": emp.current_health_score,
                    "risk_level": emp.risk_level
                }
                for emp in employees
            ]
        }
    except Exception as e:
        logger.error(f"Error getting at-risk employees: {e}")
        raise HTTPException(status_code=400, detail=str(e))
