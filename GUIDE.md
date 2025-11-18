# Руководство по настройке и использованию VPN Telegram-бота

Это руководство поможет вам настроить и запустить Telegram-бота для раздачи VPN.

## 1. Настройка

### 1.1. Docker и Docker Compose

Убедитесь, что на вашем сервере установлены [Docker](https://docs.docker.com/engine/install/) и [Docker Compose](https://docs.docker.com/compose/install/).

### 1.2. Автоматическая настройка (рекомендуется)

Для быстрой и простой настройки запустите интерактивный скрипт `setup.sh`:

```bash
bash setup.sh
```

Скрипт задаст вам несколько вопросов и автоматически создаст файл `.env` со всеми необходимыми настройками.

### 1.3. Ручная настройка

Если вы предпочитаете настраивать все вручную, создайте файл `.env` в корневом каталоге проекта и заполните его по примеру ниже:

```
# Telegram Bot Configuration
BOT_TOKEN=123456:ABC-DEF1234567890
ADMIN_ID=123456789
CHANNEL_ID=@your_channel_name

# Remnawave API Configuration
API_BASE_URL=https://panel.astracat.ru/api
API_TOKEN=your_remnawave_api_token
```

**Описание полей:**

-   `BOT_TOKEN`: Вставьте сюда токен вашего Telegram-бота (от [@BotFather](https://t.me/BotFather)).
-   `ADMIN_ID`: Укажите ваш Telegram User ID (от [@userinfobot](https://t.me/userinfobot)).
-   `CHANNEL_ID`: Укажите юзернейм вашего канала (например, `@your_channel_name`). Бот должен быть администратором в канале.
-   `API_BASE_URL`: URL вашего Remnawave API.
-   `API_TOKEN`: Ваш токен для Remnawave API.

## 2. Запуск бота

После настройки запустите бота с помощью Docker Compose:

```bash
docker-compose up -d
```

### Основные команды Docker Compose

-   **Запустить бота:** `docker-compose up -d`
-   **Остановить бота:** `docker-compose down`
-   **Посмотреть логи:** `docker-compose logs -f`
-   **Пересобрать и запустить:** `docker-compose up -d --build`

## 3. Как пользоваться ботом

### 3.1. Для пользователей

-   **`/start`**: Начало работы с ботом.
-   **🚀 Получить подписку**: Получить зашифрованную ссылку (`happ://crypt3/...`).
-   **📊 Моя статистика**: Узнать статистику трафика и HWID.
-   **🗑 Удалить ключ**: Удалить свой ключ.

### 3.2. Для администратора

-   **`/admin`**: Доступ к админ-панели.
    -   **📊 Статистика**: Общая статистика по пользователям.
    -   **👥 Пользователи**: Список всех пользователей.
