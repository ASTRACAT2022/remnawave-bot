#!/bin/bash

# Скрипт для интерактивной настройки и создания .env файла

echo "👋 Добро пожаловать в скрипт настройки VPN-бота!"
echo "Сейчас я задам несколько вопросов, чтобы сгенерировать для вас файл конфигурации (.env)."
echo "---"

# Запрашиваем данные у пользователя
read -p "🔹 Введите токен вашего Telegram-бота (полученный от @BotFather): " BOT_TOKEN
read -p "🔹 Введите ваш Telegram User ID (полученный от @userinfobot): " ADMIN_ID
read -p "🔹 Введите юзернейм вашего Telegram-канала (в формате @your_channel_name): " CHANNEL_ID
read -p "🔹 Введите базовый URL вашего Remnawave API (например, https://panel.astracat.ru/api): " API_BASE_URL
read -p "🔹 Введите ваш токен для доступа к Remnawave API: " API_TOKEN

# Создаем .env файл
cat << EOF > .env
# Telegram Bot Configuration
BOT_TOKEN=${BOT_TOKEN}
ADMIN_ID=${ADMIN_ID}
CHANNEL_ID=${CHANNEL_ID}

# Remnawave API Configuration
API_BASE_URL=${API_BASE_URL}
API_TOKEN=${API_TOKEN}
EOF

echo ""
echo "✅ Файл .env успешно создан!"
echo "Теперь вы можете запустить бота командой: docker-compose up -d"
