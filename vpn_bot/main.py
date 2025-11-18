# main.py
import telebot
from telebot import types
import logging
import time
import threading

# Local imports
from .remnawave_api import RemnawaveAPI
from .config import BOT_TOKEN, ADMIN_ID, CHANNEL_ID

# Initialize bot
bot = telebot.TeleBot(BOT_TOKEN)
api = RemnawaveAPI()

# Logging setup
logging.basicConfig(level=logging.INFO)

import json

# --- Database Functions ---
DB_FILE = 'vpn_bot/database.json'

def load_user_data():
    """Loads user data from the JSON file."""
    try:
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_user_data(data):
    """Saves user data to the JSON file."""
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=4)

user_data = load_user_data()

# --- Helper Functions ---

def is_subscribed(user_id):
    """Checks if a user is subscribed to the channel."""
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception as e:
        logging.error(f"Error checking subscription for user {user_id}: {e}")
        return False

def get_user_or_start(message):
    """A helper function to get user's data or initialize it."""
    user_id = str(message.from_user.id)  # Use string for user ID in JSON
    if user_id not in user_data:
        username = message.from_user.username if message.from_user.username else f"user_{user_id}"
        user_data[user_id] = {
            'username': username,
            'has_key': False,
            'uuid': None,
            'hwid_limit': 1,  # Default HWID limit
        }
        save_user_data(user_data)
    return user_data[user_id]

# --- Bot Handlers ---

@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Handles the /start command."""
    user_id = message.from_user.id
    username = message.from_user.username if message.from_user.username else f"user_{user_id}"
    
    if not is_subscribed(user_id):
        markup = types.InlineKeyboardMarkup()
        # Убираем символ '@' из имени канала, если он есть, для корректной ссылки
        channel_name = CHANNEL_ID.lstrip('@')
        channel_btn = types.InlineKeyboardButton("✅ Подписаться", url=f"https://t.me/{channel_name}")
        markup.add(channel_btn)
        bot.reply_to(message, "❗️ Для использования бота, пожалуйста, подпишитесь на наш канал.", reply_markup=markup)
        return

    get_user_or_start(message)
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton("🚀 Получить подписку")
    item2 = types.KeyboardButton("📊 Моя статистика")
    item3 = types.KeyboardButton("🗑 Удалить ключ")
    markup.add(item1, item2, item3)
    
    bot.send_message(message.chat.id, f"👋 Привет, {username}! Добро пожаловать в наш VPN бот.", reply_markup=markup)

@bot.message_handler(func=lambda message: message.text == "🚀 Получить подписку")
def get_subscription(message):
    """Handles the 'Get Subscription' button."""
    user_id = message.from_user.id
    user = get_user_or_start(message)

    if not is_subscribed(user_id):
        bot.reply_to(message, "Вы должны быть подписаны на канал для получения ключа.")
        return

    if user['has_key']:
        bot.reply_to(message, "У вас уже есть активный ключ.")
        return

    # --- API Call to Create User ---
    try:
        response = api.create_user(user['username'])
        if response and response.get('success'):
            subscription_link = response.get('sub_link')
            encrypted_link = api.encrypt_link(subscription_link)
            
            if not encrypted_link:
                bot.reply_to(message, "Не удалось зашифровать ссылку. Попробуйте позже.")
                return

            user['has_key'] = True
            user['uuid'] = response.get('uuid')
            save_user_data(user_data)
            bot.reply_to(message, f"🎉 Ваш VPN ключ создан! \n\n {encrypted_link}")
            bot.send_message(ADMIN_ID, f"🎉 Новый пользователь {user['username']} получил ключ.")
        else:
            bot.reply_to(message, "Не удалось создать ключ. Попробуйте позже.")
    except Exception as e:
        logging.error(f"API Error creating user: {e}")
        bot.reply_to(message, "Произошла ошибка. Пожалуйста, попробуйте еще раз.")

@bot.message_handler(func=lambda message: message.text == "📊 Моя статистика")
def my_stats(message):
    """Handles the 'My Stats' button."""
    user = get_user_or_start(message)

    if not user['has_key']:
        bot.reply_to(message, "У вас нет активного ключа для просмотра статистики.")
        return
        
    # --- API Call to Get User Stats ---
    try:
        stats = api.get_user_stats(user['username'])
        if stats:
            bot.reply_to(message, f"📊 Ваша статистика:\n"
                                  f"Использовано трафика: {stats['traffic_usage']} GB\n"
                                  f"HWID's: {stats['hwid_count']}/{user['hwid_limit']}")
        else:
            bot.reply_to(message, "Не удалось получить статистику.")
    except Exception as e:
        logging.error(f"API Error getting stats: {e}")
        bot.reply_to(message, "Произошла ошибка.")

@bot.message_handler(func=lambda message: message.text == "🗑 Удалить ключ")
def delete_key(message):
    """Handles the 'Delete Key' button."""
    user = get_user_or_start(message)

    if not user['has_key']:
        bot.reply_to(message, "У вас нет ключа для удаления.")
        return

    # --- API Call to Delete User ---
    try:
        if api.delete_user(user['username']):
            user['has_key'] = False
            bot.reply_to(message, "🗑 Ваш ключ был успешно удален.")
        else:
            bot.reply_to(message, "Не удалось удалить ключ.")
    except Exception as e:
        logging.error(f"API Error deleting key: {e}")
        bot.reply_to(message, "Произошла ошибка.")

# --- Admin Panel ---

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    """Displays the admin panel."""
    if message.from_user.id != ADMIN_ID:
        bot.reply_to(message, "У вас нет доступа к этой команде.")
        return
    
    markup = types.InlineKeyboardMarkup()
    stats_btn = types.InlineKeyboardButton("📊 Статистика", callback_data="admin_stats")
    users_btn = types.InlineKeyboardButton("👥 Пользователи", callback_data="admin_users")
    markup.add(stats_btn, users_btn)
    
    bot.send_message(message.chat.id, "Добро пожаловать в админ-панель!", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith('admin_'))
def admin_callbacks(call):
    """Handles admin panel callbacks."""
    if call.from_user.id != ADMIN_ID:
        return

    action = call.data.split('_')[1]

    if action == "stats":
        try:
            all_users = api.get_all_users()
            total_users = len(all_users) if all_users else 0
            # Note: active_keys might need a more specific API endpoint if available
            active_keys = total_users  # Assuming all users from API are active
            bot.answer_callback_query(call.id, f"Всего пользователей: {total_users}\nАктивных ключей: {active_keys}")
        except Exception as e:
            logging.error(f"API Error getting all users: {e}")
            bot.answer_callback_query(call.id, "Не удалось получить статистику.")

    elif action == "users":
        try:
            all_users = api.get_all_users()
            if all_users:
                user_list = "\n".join([f"- {user.get('username', 'N/A')}" for user in all_users])
                bot.send_message(call.message.chat.id, f"👥 Список пользователей:\n{user_list}")
            else:
                bot.send_message(call.message.chat.id, "Пользователи не найдены.")
        except Exception as e:
            logging.error(f"API Error getting all users: {e}")
            bot.send_message(call.message.chat.id, "Не удалось получить список пользователей.")

# --- Polling ---
def main():
    while True:
        try:
            bot.polling(none_stop=True)
        except Exception as e:
            logging.error(f"Bot polling error: {e}")
            time.sleep(15)

if __name__ == '__main__':
    main()
