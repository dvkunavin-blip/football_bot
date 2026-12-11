from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu() -> ReplyKeyboardMarkup:
    """Создает и возвращает главное меню с кнопками."""
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn_player = KeyboardButton("⚽ Игроки")
    btn_top = KeyboardButton("🏆 Бомбардиры")
    btn_history = KeyboardButton("🕒 История")
    btn_help = KeyboardButton("❓ Помощь")

    markup.add(btn_player, btn_top, btn_history, btn_help)
    return markup