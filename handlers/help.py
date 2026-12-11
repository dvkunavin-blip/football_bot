from telebot import TeleBot
from telebot.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from keyboards import get_main_menu

def register_help_handler(bot: TeleBot) -> None:
    @bot.message_handler(commands=['help'])
    def send_help(message: Message) -> None:
        text = (
            "🤖 Справочник команд:\n\n"
            "Вы можете использовать как команды, так и кнопки в главном меню.\n\n"
            "/player — просмотр игроков\n"
            "/top_scorers — лучшие бомбардиры\n"
            "/history — история запросов\n"
            "/help — эта справка"
        )
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_help"))
        bot.reply_to(message, text, reply_markup=markup) # Убрали parse_mode='Markdown'

    @bot.callback_query_handler(func=lambda call: call.data == "main_menu_help")
    def back_to_main(call: CallbackQuery) -> None:
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(call.message.chat.id, "🏠 Главное меню:", reply_markup=get_main_menu())