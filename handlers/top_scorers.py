from telebot import TeleBot
from telebot.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from api import get_top_scorers
from models import SearchHistory
from keyboards import get_main_menu

LEAGUES = {
    39: "Англия (Премьер-лига)",
    140: "Испания (Ла Лига)",
    135: "Италия (Серия А)",
    78: "Германия (Бундеслига)",
    61: "Франция (Лига 1)",
    253: "США (MLS)"
}


def choose_league_top_menu(bot: TeleBot, message: Message) -> None:
    markup = InlineKeyboardMarkup(row_width=2)
    buttons = [InlineKeyboardButton(text=name, callback_data=f"top_league_{id}") for id, name in LEAGUES.items()]
    markup.add(*buttons)
    markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_top"))
    bot.send_message(message.chat.id, "Выберите лигу для топа бомбардиров:", reply_markup=markup)


def register_top_scorers_handler(bot: TeleBot) -> None:
    @bot.message_handler(commands=['top_scorers'])
    def cmd_top(message: Message) -> None:
        choose_league_top_menu(bot, message)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('top_league_'))
    def show_top(call: CallbackQuery) -> None:
        league_id = int(call.data.split('_')[2])
        league_name = LEAGUES[league_id]
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="Загружаю... ⏳")

        scorers = get_top_scorers(league_id)
        if not scorers:
            bot.edit_message_text("Не удалось загрузить.", call.message.chat.id, call.message.message_id)
            return

        text = f"⚽ *Топ-10 бомбардиров ({league_name}):*\n\n"
        for i, item in enumerate(scorers[:10], start=1):
            text += f"{i}. *{item['player']['name']}* ({item['statistics'][0]['team']['name']}) — {item['statistics'][0]['goals']['total']} гол(ов)\n"

        SearchHistory.create(user_id=call.from_user.id, command="/top_scorers", query=f"Топ: {league_name}")

        markup = InlineKeyboardMarkup().add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_top"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=text,
                              parse_mode='Markdown', reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data == "main_menu_top")
    def back_to_main(call: CallbackQuery) -> None:
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(call.message.chat.id, "🏠 Главное меню:", reply_markup=get_main_menu())