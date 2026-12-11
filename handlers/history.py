from telebot import TeleBot
from telebot.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from models import SearchHistory
from keyboards import get_main_menu


def show_history_menu(bot: TeleBot, message: Message) -> None:
    records = SearchHistory.select().where(SearchHistory.user_id == message.from_user.id).order_by(
        SearchHistory.created_at.desc()).limit(10)

    if not records:
        bot.send_message(message.chat.id, "У вас пока нет истории запросов.", reply_markup=get_main_menu())
        return

    text = "🕒 Ваши последние 10 запросов:\n\n"
    for record in records:
        text += f"📅 {record.created_at.strftime('%d.%m.%Y %H:%M')}\n🔎 {record.command}: {record.query}\n\n"

    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🗑 Очистить историю", callback_data="clear_history"))
    markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_hist"))
    bot.send_message(message.chat.id, text, reply_markup=markup)  # Убрали Markdown


def register_history_handler(bot: TeleBot) -> None:
    @bot.message_handler(commands=['history'])
    def cmd_history(message: Message) -> None:
        show_history_menu(bot, message)

    @bot.callback_query_handler(func=lambda call: call.data == "clear_history")
    def clear_history(call: CallbackQuery) -> None:
        SearchHistory.delete().where(SearchHistory.user_id == call.from_user.id).execute()
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="✅ История очищена.")

    @bot.callback_query_handler(func=lambda call: call.data == "main_menu_hist")
    def back_to_main(call: CallbackQuery) -> None:
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(call.message.chat.id, "🏠 Главное меню:", reply_markup=get_main_menu())