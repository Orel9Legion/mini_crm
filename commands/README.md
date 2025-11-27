# Management Commands

Команды для управления базой данных и другими операциями.

## Доступные команды:

### Заполнить БД тестовыми данными
```bash
python commands/seed_db.py
```

### Очистить БД
```bash
python commands/clear_db.py
```

## Создание новых команд:

1. Создай файл `commands/my_command.py`
2. Реализуй async функцию
3. Добавь `if __name__ == "__main__": asyncio.run(my_function())`
4. Запускай через `python commands/my_command.py`
