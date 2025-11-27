from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Lead
from schemas import LeadResponse

router = APIRouter(
    prefix="/leads",
    tags=["Leads"]
)


@router.get("/", response_model=list[LeadResponse])
async def get_leads(db: AsyncSession = Depends(get_db)):
    """Получить список всех лидов"""
    result = await db.execute(select(Lead).options(selectinload(Lead.contacts)))
    leads = result.scalars().all()
    return leads


@router.get("/{lead_id}", response_model=LeadResponse)
async def get_lead(lead_id: int, db: AsyncSession = Depends(get_db)):
    """Получить лида по ID"""
    result = await db.execute(
        select(Lead)
        .where(Lead.id == lead_id)
        .options(selectinload(Lead.contacts))
    )
    lead = result.scalar_one_or_none()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead
