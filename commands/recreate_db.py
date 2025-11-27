"""Команда для пересоздания БД (только для разработки!)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import asyncio
from database import engine, Base
# Импортируем модели для регистрации в metadata
from models import Lead, Source, Contact, Operator, OperatorSource


async def recreate_database():
    """Пересоздать БД напрямую из моделей (БЕЗ миграций)"""
    async with engine.begin() as conn:
        # Удаляем все таблицы
        await conn.run_sync(Base.metadata.drop_all)
        print("🗑️  Старые таблицы удалены")
        
        # Создаём заново
        await conn.run_sync(Base.metadata.create_all)
        print("✅ Таблицы созданы заново")


if __name__ == "__main__":
    asyncio.run(recreate_database())
