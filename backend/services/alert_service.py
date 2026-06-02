import logging
from typing import Optional, List
from datetime import datetime, timedelta
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from models.postgres_models import Alert, Employee, SurveyResponse, RiskLevel
from config.database import get_redis

logger = logging.getLogger(__name__)

class AlertService:
    """
    Service for managing alerts based on employee health and risk levels.
    """

    # Alert templates based on risk flags
    ALERT_TEMPLATES = {
        "burnout": {
            "title": "🚨 Burnout Risk Detected",
            "description": "Employee showing signs of burnout - exhaustion, fatigue, or stress overload detected.",
            "risk_level": "high"
        },
        "resignation_risk": {
            "title": "⚠️ Resignation Risk",
            "description": "Employee mentions resignation or job search - immediate manager follow-up recommended.",
            "risk_level": "critical"
        },
        "mental_health": {
            "title": "🩹 Mental Health Concern",
            "description": "Survey responses indicate potential mental health concerns. Employee may benefit from support.",
            "risk_level": "high"
        },
        "workplace_conflict": {
            "title": "⚔️ Workplace Conflict",
            "description": "Potential workplace conflict, harassment, or toxic behavior reported.",
            "risk_level": "high"
        },
        "workload": {
            "title": "📊 Workload Concern",
            "description": "Employee reporting excessive workload or unrealistic deadlines.",
            "risk_level": "medium"
        },
        "management_issues": {
            "title": "👔 Management Issue",
            "description": "Employee has concerns about management or leadership.",
            "risk_level": "medium"
        },
    }

    @staticmethod
    async def create_alerts_from_survey(
        db: AsyncSession,
        survey_response_id: str,
        employee_id: Optional[str],
        risk_flags: List[str],
        health_score: float,
        department_id: Optional[str] = None
    ) -> List[Alert]:
        """
        Create alerts based on survey analysis and risk flags.
        """
        alerts = []

        try:
            # Create alert for each risk flag
            for flag in risk_flags:
                if flag in AlertService.ALERT_TEMPLATES:
                    template = AlertService.ALERT_TEMPLATES[flag]

                    alert = Alert(
                        employee_id=employee_id,
                        survey_response_id=survey_response_id,
                        department_id=department_id,
                        title=template["title"],
                        description=template["description"],
                        risk_level=template["risk_level"],
                        is_resolved=False
                    )
                    db.add(alert)
                    alerts.append(alert)

            # Create critical alert if health score is very low
            if health_score < 25:
                alert = Alert(
                    employee_id=employee_id,
                    survey_response_id=survey_response_id,
                    department_id=department_id,
                    title="🚨 Critical Health Alert",
                    description=f"Critical health score detected ({health_score:.1f}/100). Immediate intervention recommended.",
                    risk_level="critical",
                    is_resolved=False
                )
                db.add(alert)
                alerts.append(alert)

            await db.commit()
            logger.info(f"Created {len(alerts)} alerts for survey {survey_response_id}")

        except Exception as e:
            logger.error(f"Error creating alerts: {e}")
            await db.rollback()
            raise

        return alerts

    @staticmethod
    async def get_pending_alerts(
        db: AsyncSession,
        department_id: Optional[str] = None,
        limit: int = 50
    ) -> List[Alert]:
        """Get unresolved alerts, optionally filtered by department"""
        try:
            query = select(Alert).filter(Alert.is_resolved == False)

            if department_id:
                query = query.filter(Alert.department_id == department_id)

            query = query.order_by(Alert.created_at.desc()).limit(limit)
            result = await db.execute(query)
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Error fetching alerts: {e}")
            return []

    @staticmethod
    async def resolve_alert(
        db: AsyncSession,
        alert_id: str,
        resolved_by: str
    ) -> Optional[Alert]:
        """Resolve an alert"""
        try:
            result = await db.execute(select(Alert).filter(Alert.id == alert_id))
            alert = result.scalar_one_or_none()

            if alert:
                alert.is_resolved = True
                alert.resolved_at = datetime.utcnow()
                alert.resolved_by = resolved_by
                await db.commit()
                logger.info(f"Alert {alert_id} resolved by {resolved_by}")
                return alert

        except Exception as e:
            logger.error(f"Error resolving alert: {e}")
            await db.rollback()

        return None

    @staticmethod
    async def get_at_risk_employees(
        db: AsyncSession,
        department_id: Optional[str] = None
    ) -> List[Employee]:
        """Get employees with high or critical risk levels"""
        try:
            query = select(Employee).filter(
                Employee.risk_level.in_([RiskLevel.HIGH, RiskLevel.CRITICAL])
            )

            if department_id:
                query = query.filter(Employee.department_id == department_id)

            result = await db.execute(query)
            return result.scalars().all()
        except Exception as e:
            logger.error(f"Error fetching at-risk employees: {e}")
            return []

    @staticmethod
    async def cache_alert_summary(redis_conn, department_id: str, summary: dict):
        """Cache alert summary for quick dashboard access"""
        try:
            cache_key = f"alert_summary:{department_id}"
            import json
            await redis_conn.setex(
                cache_key,
                3600,  # 1 hour expiration
                json.dumps(summary)
            )
        except Exception as e:
            logger.error(f"Error caching alert summary: {e}")
