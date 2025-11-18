# config.py
import os

# Telegram Bot Configuration
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = int(os.environ.get("ADMIN_ID", 0))
CHANNEL_ID = os.environ.get("CHANNEL_ID")

# Remnawave API Configuration
API_BASE_URL = os.environ.get("API_BASE_URL")
API_TOKEN = os.environ.get("API_TOKEN")

# Проверяем, что все обязательные переменные окружения установлены
if not all([BOT_TOKEN, ADMIN_ID, CHANNEL_ID, API_BASE_URL, API_TOKEN]):
    raise ValueError("Одна или несколько обязательных переменных окружения не установлены.")
