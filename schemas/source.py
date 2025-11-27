from pydantic import BaseModel
from datetime import datetime


class SourceCreate(BaseModel):
    """DTO для создания источника"""
    name: str
    description: str | None = None


class SourceUpdate(BaseModel):
    """DTO для обновления источника"""
    name: str | None = None
    description: str | None = None


class SourceResponse(BaseModel):
    """DTO для ответа API"""
    id: int
    name: str
    description: str | None
    created_at: datetime
    
    class Config:
        from_attributes = True
