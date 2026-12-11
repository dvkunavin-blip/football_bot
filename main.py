import telebot
import threading
import os
from flask import Flask
from telebot.types import Message
from config import BOT_TOKEN
from handlers.help import register_help_handler
from handlers.player import register_player_handler
from handlers.history import register_history_handler
from handlers.top_scorers import register_top_scorers_handler
from models import init_db
from keyboards import get_main_menu

# --- 1. СОЗДАЕМ ВЕБ-СЕРВЕР ДЛЯ RENDER ---
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

@app.route('/health')
def health():
    return "OK"

# --- 2. НАСТРАИВАЕМ БОТА ---
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'hello-world'])
def send_welcome(message: Message):
    bot.send_message(message.chat.id, "👋 Привет! Выберите раздел с помощью кнопок внизу:", reply_markup=get_main_menu())

@bot.message_handler(func=lambda message: message.text == "⚽ Игроки")
def btn_player(message: Message):
    from handlers.player import choose_league_menu
    choose_league_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "🏆 Бомбардиры")
def btn_top(message: Message):
    from handlers.top_scorers import choose_league_top_menu
    choose_league_top_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "🕒 История")
def btn_hist(message: Message):
    from handlers.history import show_history_menu
    show_history_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "❓ Помощь")
def btn_help(message: Message):
    bot.send_message(message.chat.id, "🤖 Справочник команд:\n\n/player — игроки\n/top_scorers — бомбардиры\n/history — история", reply_markup=get_main_menu())

@bot.message_handler(func=lambda message: message.text == "Привет")
def say_hello(message: Message):
    bot.reply_to(message, "Привет!")

register_help_handler(bot)
register_player_handler(bot)
register_history_handler(bot)
register_top_scorers_handler(bot)

# --- 3. ЗАПУСК ---
def run_bot():
    init_db()
    print("Бот запущен...")
    bot.polling(none_stop=True)

if __name__ == "__main__":
    # Запускаем бота в фоне
    threading.Thread(target=run_bot, daemon=True).start()
    # Запускаем веб-сервер для Render (порт Render дает сам)
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)