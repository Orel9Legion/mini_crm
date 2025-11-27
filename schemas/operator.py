from pydantic import BaseModel, EmailStr
from datetime import datetime


class OperatorCreate(BaseModel):
    """DTO для создания оператора"""
    name: str
    email: EmailStr
    contact_limit: int = 10


class OperatorUpdate(BaseModel):
    """DTO для обновления оператора"""
    name: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None
    contact_limit: int | None = None


class OperatorResponse(BaseModel):
    """DTO для ответа API"""
    id: int
    name: str
    email: str
    is_active: bool
    contact_limit: int
    created_at: datetime
    
    class Config:
        from_attributes = True
