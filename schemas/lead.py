from pydantic import BaseModel
from datetime import datetime


class LeadBase(BaseModel):
    """Базовые поля лида"""
    external_id: str | None = None
    phone: str | None = None
    email: str | None = None


class LeadCreate(BaseModel):
    """DTO для создания лида"""
    external_id: str | None = None
    phone: str | None = None
    email: str | None = None


class LeadUpdate(BaseModel):
    """DTO для обновления лида"""
    external_id: str | None = None
    phone: str | None = None
    email: str | None = None


class LeadContactResponse(BaseModel):
    """DTO для ответа API с контактами"""
    id: int
    message: str | None = None
    contacted_at: datetime

class LeadResponse(BaseModel):
    """DTO для ответа API"""
    id: int
    external_id: str | None
    phone: str | None
    email: str | None
    created_at: datetime
    contacts: list[LeadContactResponse] = []
    
    class Config:
        from_attributes = True


