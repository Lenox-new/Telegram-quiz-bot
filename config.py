# config.py с отладкой
import os
from pathlib import Path
from dotenv import load_dotenv

# Полный путь к .env
env_path = Path('.') / '.env'
print(f"Ищем .env по пути: {env_path.absolute()}")
print(f"Файл .env существует: {env_path.exists()}")

# Пробуем загрузить
load_dotenv(dotenv_path=env_path)

# Проверяем что загрузилось
print(f"Переменные окружения: {os.environ.get('BOT_TOKEN', 'НЕ НАЙДЕНО')}")

API_TOKEN = os.getenv('BOT_TOKEN')
DB_NAME = os.getenv('DB_NAME', 'quiz_bot.db')

if not API_TOKEN:
    raise ValueError(f"BOT_TOKEN не найден. Проверьте файл .env в {env_path.absolute()}")
else:
    print(f"✅ Токен загружен успешно (длина: {len(API_TOKEN)} символов)")