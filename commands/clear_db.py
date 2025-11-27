"""Команда для очистки БД"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import asyncio
from database import AsyncSessionLocal
from models import Contact, OperatorSource, Lead, Operator, Source


async def clear_database():
    """Очистить всю БД"""
    async with AsyncSessionLocal() as db:
        print("🗑️  Начинаем очистку БД...")
        
        # Удаляем в правильном порядке (из-за foreign keys)
        await db.execute(Contact.__table__.delete())
        await db.execute(OperatorSource.__table__.delete())
        await db.execute(Lead.__table__.delete())
        await db.execute(Operator.__table__.delete())
        await db.execute(Source.__table__.delete())
        
        await db.commit()
        print("✅ База данных очищена")


if __name__ == "__main__":
    asyncio.run(clear_database())
