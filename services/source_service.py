"""Source service - business logic for sources and operator weights"""

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException

from database import get_db
from models import Source, OperatorSource, Operator
from schemas.source_config import SourceConfigUpdate


class SourceService:
    """Сервис для работы с источниками и весами операторов"""
    
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db
    
    async def update_source_configs(
        self,
        source_id: int,
        source_config: SourceConfigUpdate,
    ) -> dict:
        """
        Обновить веса операторов для источника (upsert)
        
        Args:
            db: Асинхронная сессия БД
            source_id: ID источника
            weights_data: Список {'operator_id': int, 'weight': int}
            
        Returns:
            dict с source_id и обновленными весами
            
        Raises:
            HTTPException: 404 если источник или операторы не найдены
        """
        await self.get_source_or_404(source_id)
        
        operator_ids: list[int] = [item.operator_id for item in source_config]
        await self.validate_operators_exist(operator_ids)
        
        current_weights = await self.get_current_weights(source_id)
        
        await self.update_configs(source_config, current_weights)
        await self.create_configs(source_config, current_weights, source_id, operator_ids)
        await self.delete_configs(current_weights, source_id, operator_ids)
        
        await self.db.commit()
        
        result = await self.db.execute(
            select(OperatorSource).where(OperatorSource.source_id == source_id)
        )
        weights = result.scalars().all()
        
        return {
            "source_id": source_id,
            "weights": [
                {"operator_id": w.operator_id, "weight": w.weight}
                for w in weights
            ]
        }

    async def get_source_or_404(self, source_id: int) -> Source:
        """Проверить существование источника по ID"""
        source = await self.db.get(Source, source_id)
        if not source:
            raise HTTPException(status_code=404, detail="Source not found")
        return source
    
    async def validate_operators_exist(self, operator_ids: list[int]) -> set[int]:
        result = await self.db.execute(
            select(Operator.id).where(Operator.id.in_(operator_ids))
        )
        existing_operator_ids = set(result.scalars().all())
        missing_ids = set(operator_ids) - existing_operator_ids
        
        if missing_ids:
            raise HTTPException(
                status_code=404,
                detail=f"Operators not found: {sorted(missing_ids)}"
            )
        return existing_operator_ids
    
    async def get_current_weights(self, source_id: int) -> dict[int, OperatorSource]:
        """Получить текущие веса операторов для источника"""
        result = await self.db.execute(
            select(OperatorSource).where(OperatorSource.source_id == source_id)
        )
        return {w.operator_id: w for w in result.scalars().all()}
    
    def update_configs(
        self, 
        source_config: list[SourceConfigUpdate], 
        current_weights: dict[int, OperatorSource],
    ):
        """Обновить существующие веса операторов"""
        for item in source_config:
            if item.operator_id in current_weights:
                current_weights[item.operator_id].weight = item.weight
                
    def create_configs(
        self,
        source_config: SourceConfigUpdate,
        current_weights: dict[int, OperatorSource],
        source_id: int,
        operator_ids: list[int]
    ):
        """Создать новые веса операторов"""
        operator_ids_set = set(operator_ids)
        new_ids = operator_ids_set - set(current_weights.keys())
        
        for item in source_config:
            if item.operator_id in new_ids:
                weight = OperatorSource(
                    source_id=source_id,
                    operator_id=item.operator_id,
                    weight=item.weight
                )
                self.db.add(weight)
                
    async def delete_configs(
        self,
        current_weights: dict[int, OperatorSource],
        source_id: int,
        operator_ids: set[int]
    ):
        """Удалить веса операторов, отсутствующие в новом конфиге"""
        removed_ids = set(current_weights.keys()) - set(operator_ids)
        if removed_ids:
            await self.db.execute(
                delete(OperatorSource).where(
                    OperatorSource.source_id == source_id,
                    OperatorSource.operator_id.in_(removed_ids)
                )
            )
        
    