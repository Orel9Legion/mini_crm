from pydantic import BaseModel
from datetime import datetime


class ContactCreate(BaseModel):
    """DTO для создания контакта"""
    lead_external_id: str
    lead_phone: str | None = None
    lead_email: str | None = None
    source_id: int
    message: str | None = None


class ContactResponse(BaseModel):
    """DTO для ответа API"""
    id: int
    lead_id: int
    source_id: int
    message: str | None
    contacted_at: datetime
    
    class Config:
        from_attributes = True


class ContactDistributionItem(BaseModel):
    """Элемент контакта в распределении"""
    contact_id: int
    lead_id: int
    contacted_at: datetime


class OperatorSourceDistribution(BaseModel):
    """Распределение контактов для пары оператор-источник"""
    operator_id: int
    operator_name: str
    source_id: int
    contacts: list[ContactDistributionItem]