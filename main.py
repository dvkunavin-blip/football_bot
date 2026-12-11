import telebot
from telebot.types import Message
from config import BOT_TOKEN
from handlers.help import register_help_handler
from handlers.player import register_player_handler, choose_league_menu
from handlers.history import register_history_handler, show_history_menu
from handlers.top_scorers import register_top_scorers_handler, choose_league_top_menu
from models import init_db
from keyboards import get_main_menu

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'hello-world'])
def send_welcome(message: Message):
    bot.send_message(message.chat.id, "👋 Привет! Выберите раздел с помощью кнопок внизу:", reply_markup=get_main_menu())

# --- ОБРАБОТЧИКИ ТЕКСТОВЫХ КНОПОК ---
# Мы просто вызываем функции, которые написали в handlers.

@bot.message_handler(func=lambda message: message.text == "⚽ Игроки")
def btn_player(message: Message):
    choose_league_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "🏆 Бомбардиры")
def btn_top(message: Message):
    choose_league_top_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "🕒 История")
def btn_hist(message: Message):
    show_history_menu(bot, message)

@bot.message_handler(func=lambda message: message.text == "❓ Помощь")
def btn_help(message: Message):
    # Просто эмулируем команду help для пользователя
    bot.send_message(message.chat.id, "🤖 Справочник команд:\n\n/player — игроки\n/top_scorers — бомбардиры\n/history — история", reply_markup=get_main_menu())

@bot.message_handler(func=lambda message: message.text == "Привет")
def say_hello(message: Message):
    bot.reply_to(message, "Привет!")

register_help_handler(bot)
register_player_handler(bot)
register_history_handler(bot)
register_top_scorers_handler(bot)

if __name__ == "__main__":
    init_db()
    print("Бот запущен...")
    bot.polling(none_stop=True)