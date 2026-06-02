from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from uuid import UUID
from models.postgres_models import Employee, Department
from schemas.employee import EmployeeSchema, EmployeeCreateSchema, EmployeeUpdateSchema
from config.database import get_db
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/employees", tags=["employees"])

@router.post("/", response_model=EmployeeSchema)
async def create_employee(
    employee: EmployeeCreateSchema,
    db: AsyncSession = Depends(get_db)
):
    """Create a new employee"""
    try:
        db_employee = Employee(**employee.dict())
        db.add(db_employee)
        await db.commit()
        await db.refresh(db_employee)
        return db_employee
    except Exception as e:
        logger.error(f"Error creating employee: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[EmployeeSchema])
async def list_employees(
    department_id: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """List all employees, optionally filtered by department"""
    try:
        query = select(Employee)
        if department_id:
            query = query.filter(Employee.department_id == department_id)
        query = query.offset(skip).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()
    except Exception as e:
        logger.error(f"Error listing employees: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{employee_id}", response_model=EmployeeSchema)
async def get_employee(
    employee_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get employee by ID"""
    try:
        result = await db.execute(
            select(Employee).filter(Employee.id == employee_id)
        )
        employee = result.scalar_one_or_none()
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")
        return employee
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting employee: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{employee_id}", response_model=EmployeeSchema)
async def update_employee(
    employee_id: str,
    employee_update: EmployeeUpdateSchema,
    db: AsyncSession = Depends(get_db)
):
    """Update employee information"""
    try:
        result = await db.execute(
            select(Employee).filter(Employee.id == employee_id)
        )
        employee = result.scalar_one_or_none()
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")

        update_data = employee_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(employee, field, value)

        await db.commit()
        await db.refresh(employee)
        return employee
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating employee: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{employee_id}")
async def delete_employee(
    employee_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Soft delete employee (mark as inactive)"""
    try:
        result = await db.execute(
            select(Employee).filter(Employee.id == employee_id)
        )
        employee = result.scalar_one_or_none()
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")

        employee.is_active = False
        await db.commit()
        return {"message": "Employee deactivated"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting employee: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{employee_id}/health")
async def get_employee_health(
    employee_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get employee health score and risk status"""
    try:
        result = await db.execute(
            select(Employee).filter(Employee.id == employee_id)
        )
        employee = result.scalar_one_or_none()
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")

        return {
            "employee_id": str(employee.id),
            "health_score": employee.current_health_score,
            "risk_level": employee.risk_level,
            "last_survey_at": employee.last_survey_at,
            "status": "at_risk" if employee.risk_level in ["high", "critical"] else "stable"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting employee health: {e}")
        raise HTTPException(status_code=400, detail=str(e))
