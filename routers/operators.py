from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Operator
from schemas import OperatorCreate, OperatorResponse

router = APIRouter(
    prefix="/operators",
    tags=["Operators"]
)


@router.get("/", response_model=list[OperatorResponse])
async def get_operators(db: AsyncSession = Depends(get_db)):
    """Получить список всех операторов"""
    result = await db.execute(select(Operator))
    operators = result.scalars().all()
    return operators


@router.get("/{operator_id}", response_model=OperatorResponse)
async def get_operator(operator_id: int, db: AsyncSession = Depends(get_db)):
    """Получить оператора по ID"""
    operator = await db.get(Operator, operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    return operator


@router.post("/")
async def create_operator(operator_data: OperatorCreate, db: AsyncSession = Depends(get_db)):
    """Создать нового оператора"""
    operator = Operator(**operator_data.model_dump())
    db.add(operator)
    await db.commit()
    await db.refresh(operator)
    return operator

@router.delete("/{operator_id}")
async def delete_operator(operator_id: int, db: AsyncSession = Depends(get_db)):
    """Удалить оператора"""
    result = await db.execute(
        delete(Operator).where(Operator.id == operator_id)
    )
    await db.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Operator not found")
    
    return {"detail": "Operator deleted successfully"}


@router.patch("/{operator_id}/activate")
async def activate_operator(operator_id: int, db: AsyncSession = Depends(get_db)):
    """Активировать оператора"""
    operator = await db.get(Operator, operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    operator.is_active = True
    await db.commit()
    await db.refresh(operator)
    return operator


@router.patch("/{operator_id}/deactivate")
async def deactivate_operator(operator_id: int, db: AsyncSession = Depends(get_db)):
    """Деактивировать оператора"""
    operator = await db.get(Operator, operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    operator.is_active = False
    await db.commit()
    await db.refresh(operator)
    return operator


@router.patch("/{operator_id}/limit", response_model=OperatorResponse)
async def update_operator_limit(
    operator_id: int,
    contact_limit: int = Body(..., embed=True),
    db: AsyncSession = Depends(get_db)
):
    """Обновить лимит лидов для оператора"""
    operator = await db.get(Operator, operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    
    operator.contact_limit = contact_limit
    await db.commit()
    await db.refresh(operator)
    return operator
