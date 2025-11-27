from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from models import Source
from schemas import SourceCreate, SourceResponse, SourceConfigUpdate
from services.source_service import SourceService

router = APIRouter(
    prefix="/sources",
    tags=["Sources"]
)


@router.get("/", response_model=list[SourceResponse])
async def get_sources(db: AsyncSession = Depends(get_db)):
    """Получить список всех источников"""
    sources = await db.execute(select(Source))
    return sources.scalars().all()

@router.get("/{source_id}", response_model=SourceResponse)
async def get_source(source_id: int, db: AsyncSession = Depends(get_db)):
    """Получить источник по ID"""
    source = await db.get(Source, source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    return source


@router.post("/")
async def create_source(source_data: SourceCreate, db: AsyncSession = Depends(get_db)):
    """Создать новый источник"""
    source = Source(**source_data.model_dump())
    db.add(source)
    await db.commit()
    await db.refresh(source)
    return source


@router.delete("/{source_id}")
async def delete_source(source_id: int, db: AsyncSession = Depends(get_db)):
    """Удалить источник"""
    result = await db.execute(
        delete(Source).where(Source.id == source_id)
    )
    await db.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Source not found")
    
    return {"detail": "Source deleted successfully"}


@router.patch("/{source_id}/configs")
async def update_source_configs(
    source_id: int,
    source_config: SourceConfigUpdate,
    service: SourceService = Depends(SourceService)
):
    """Настроить веса операторов для источника (upsert)"""
    return await service.update_source_configs(source_id, source_config.weights)