"""Конфигурация проекта (аналог settings.py в Django)"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Корневая директория проекта
PROJECT_ROOT = Path(__file__).parent

# Добавляем корень в sys.path для импортов
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Загружаем переменные окружения
load_dotenv()

# Database settings
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./leads.db")

# App settings
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8020"))
