"""Команда для заполнения БД тестовыми данными"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import asyncio
from sqlalchemy import select
from database import AsyncSessionLocal
from models import Lead, Source, Operator, OperatorSource


async def seed_database():
    """Заполнить БД тестовыми данными"""
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Source))
        if result.scalars().first():
            print("❌ База уже содержит данные. Пропускаем seed.")
            return
        
        print("🌱 Начинаем заполнение БД...")
        
        # Создаём источники (30 ботов)
        sources = []
        for i in range(1, 31):
            source = Source(
                name=f"source/bot{i}",
                description=f"Телеграм бот #{i}"
            )
            sources.append(source)
        
        db.add_all(sources)
        await db.flush()
        
        # Создаём операторов
        operator1 = Operator(
            name="Иван Петров",
            email="ivan@example.com",
            is_active=True,
            contact_limit=15
        )
        operator2 = Operator(
            name="Мария Сидорова",
            email="maria@example.com",
            is_active=True,
            contact_limit=10
        )
        operator3 = Operator(
            name="Петр Иванов",
            email="petr@example.com",
            is_active=False,
            contact_limit=20
        )
        
        db.add_all([operator1, operator2, operator3])
        await db.flush()
        
        # Создаём веса операторов (распределяем источники между операторами)
        weights = []
        import random
        for source in sources:
            # Случайно выбираем оператора
            operator = random.choice([operator1, operator2, operator3])
            weight = OperatorSource(
                operator_id=operator.id,
                source_id=source.id,
                weight=random.randint(1, 10)
            )
            weights.append(weight)
        
        db.add_all(weights)
        
        # Создаём тестовые лиды
        leads = [
            Lead(external_id="LEAD-001", phone="+79991234567", email="client1@test.com"),
            Lead(external_id="LEAD-002", phone="+79991234568", email="client2@test.com"),
            Lead(external_id="LEAD-003", phone="+79991234569", email="client3@test.com"),
            Lead(external_id="LEAD-004", phone="+79991234570", email="client4@test.com"),
            Lead(external_id="LEAD-005", phone="+79991234571", email="client5@test.com"),
        ]
        
        db.add_all(leads)
        
        await db.commit()
        
        print("✅ База успешно заполнена!")
        print(f"   - Источников: {len(sources)}")
        print(f"   - Операторов: 3")
        print(f"   - Весов: {len(weights)}")
        print(f"   - Лидов: {len(leads)}")


if __name__ == "__main__":
    asyncio.run(seed_database())
