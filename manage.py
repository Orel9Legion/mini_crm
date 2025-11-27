#!/usr/bin/env python
"""Management script для запуска команд (как manage.py в Django)"""
import sys
import asyncio
from pathlib import Path

# Добавляем корень проекта в sys.path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


def show_help():
    """Показать список доступных команд"""
    print("Использование: python manage.py <command>")
    print("\nДоступные команды:")
    print("  seed       - Заполнить БД тестовыми данными")
    print("  clear      - Очистить БД")
    print("  recreate   - Пересоздать БД (только для разработки!)")
    print("  runserver  - Запустить сервер")
    print("  help       - Показать это сообщение")


async def seed_db():
    """Заполнить БД тестовыми данными"""
    from commands.seed_db import seed_database
    await seed_database()


async def clear_db():
    """Очистить БД"""
    from commands.clear_db import clear_database
    await clear_database()


async def recreate_db():
    """Пересоздать БД (только для разработки!)"""
    from commands.recreate_db import recreate_database
    await recreate_database()


def run_server():
    """Запустить сервер"""
    import uvicorn
    from config import DEBUG, HOST, PORT
    
    uvicorn.run(
        "main:app",
        host=HOST,
        port=PORT,
        reload=DEBUG
    )


# Карта команд
COMMANDS = {
    'seed': seed_db,
    'clear': clear_db,
    'recreate': recreate_db,
    'runserver': run_server,
    'help': show_help,
}


def main():
    """Главная функция"""
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command not in COMMANDS:
        print(f"❌ Неизвестная команда: {command}")
        show_help()
        sys.exit(1)
    
    func = COMMANDS[command]
    
    # Если функция async - запускаем через asyncio
    if asyncio.iscoroutinefunction(func):
        asyncio.run(func())
    else:
        func()


if __name__ == "__main__":
    main()
