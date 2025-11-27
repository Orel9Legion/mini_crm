"""Схемы для настройки весов операторов по источникам"""

from pydantic import BaseModel, field_validator

from schemas.contact import ContactResponse


class OperatorSourceItem(BaseModel):
    """Элемент веса оператора"""
    operator_id: int
    weight: int
    
    @field_validator('weight')
    @classmethod
    def validate_weight(cls, v):
        if v <= 0:
            raise ValueError('Weight must be positive')
        return v


class SourceConfigUpdate(BaseModel):
    """Настройка весов для источника"""
    weights: list[OperatorSourceItem]
    
    @field_validator('weights')
    @classmethod
    def validate_weights(cls, v):
        if not v:
            raise ValueError('Weights list cannot be empty')
        
        # Проверка на дубликаты operator_id
        operator_ids = [item.operator_id for item in v]
        if len(operator_ids) != len(set(operator_ids)):
            raise ValueError('Duplicate operator_id in weights')
        
        return v
    
    
class OperatorSourceResponse(BaseModel):
    """DTO для ответа API по весам операторов для источника"""
    source_id: int
    operator_id: int
    contacts: list[ContactResponse] = []
    
    class Config:
        from_attributes = True
