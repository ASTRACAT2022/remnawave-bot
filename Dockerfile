# Используем официальный образ Python 3.12-slim
FROM python:3.12-slim

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Копируем файл с зависимостями и устанавливаем их
COPY vpn_bot/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем директорию с ботом
COPY vpn_bot/ ./vpn_bot

# Устанавливаем команду для запуска бота как модуля
# `vpn_bot.main` указывает Python запустить `main.py` внутри пакета `vpn_bot`
CMD ["python3", "-m", "vpn_bot.main"]
