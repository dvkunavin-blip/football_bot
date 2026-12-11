from telebot import TeleBot
from telebot.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from api import get_teams, get_squad, get_player_stats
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


def choose_league_menu(bot: TeleBot, message: Message) -> None:
    """Эта функция вызывается и из команды /player, и из кнопки меню."""
    markup = InlineKeyboardMarkup(row_width=2)
    buttons = [InlineKeyboardButton(text=name, callback_data=f"league_{id}") for id, name in LEAGUES.items()]
    markup.add(*buttons)
    markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_player"))
    bot.send_message(message.chat.id, "Выберите лигу:", reply_markup=markup)


def register_player_handler(bot: TeleBot) -> None:
    @bot.message_handler(commands=['player'])
    def cmd_player(message: Message) -> None:
        choose_league_menu(bot, message)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('league_'))
    def choose_team(call: CallbackQuery) -> None:
        league_id = int(call.data.split('_')[1])
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="Загружаю команды... ⏳")

        teams = get_teams(league_id)
        if not teams:
            bot.edit_message_text("Не удалось загрузить команды.", call.message.chat.id, call.message.message_id)
            return

        markup = InlineKeyboardMarkup(row_width=2)
        buttons = [InlineKeyboardButton(text=name[:20], callback_data=f"team_{id}") for id, name in teams.items()]
        markup.add(*buttons)
        markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_player"))

        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="Выберите команду:", reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('team_'))
    def show_squad(call: CallbackQuery) -> None:
        team_id = int(call.data.split('_')[1])
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="Загружаю состав... ⏳")

        players = get_squad(team_id)
        if not players:
            bot.edit_message_text("Не удалось загрузить состав.", call.message.chat.id, call.message.message_id)
            return

        markup = InlineKeyboardMarkup(row_width=2)
        buttons = [InlineKeyboardButton(text=p['name'], callback_data=f"player_{p['id']}") for p in players[:30]]
        markup.add(*buttons)
        markup.add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_player"))

        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="Выберите игрока:", reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data.startswith('player_'))
    def show_player_stats(call: CallbackQuery) -> None:
        player_id = int(call.data.split('_')[1])
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id,
                              text="Загружаю статистику... ⏳")

        player_data = get_player_stats(player_id)
        if not player_data:
            bot.edit_message_text("Не удалось загрузить статистику.", call.message.chat.id, call.message.message_id)
            return

        player = player_data["player"]
        stats = player_data["statistics"][0] if player_data["statistics"] else None

        text = f"👤 *{player['name']}*\nВозраст: {player['age']} лет\nНациональность: {player['nationality']}\n"
        if stats:
            text += f"Клуб: {stats['team']['name']}\nПозиция: {stats['games']['position'] or 'Неизвестно'}\n"
            text += f"Матчи: {stats['games']['appearences'] or 0} | Голы: {stats['goals']['total'] or 0}\n"

        SearchHistory.create(user_id=call.from_user.id, command="/player", query=f"Игрок: {player['name']}")

        markup = InlineKeyboardMarkup().add(InlineKeyboardButton("🏠 В главное меню", callback_data="main_menu_player"))

        if player.get("photo"):
            try:
                bot.send_photo(call.message.chat.id, player["photo"], caption=text, parse_mode='Markdown',
                               reply_markup=markup)
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except Exception:
                bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=text,
                                      parse_mode='Markdown', reply_markup=markup)
        else:
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=text,
                                  parse_mode='Markdown', reply_markup=markup)

    @bot.callback_query_handler(func=lambda call: call.data == "main_menu_player")
    def back_to_main(call: CallbackQuery) -> None:
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(call.message.chat.id, "🏠 Главное меню:", reply_markup=get_main_menu())