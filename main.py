import telebot
from config import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'hello-world'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот для поиска футболистов.")

@bot.message_handler(func=lambda message: message.text == "Привет")
def say_hello(message):
    bot.reply_to(message, "Привет! Напиши /help, чтобы узнать команды.")

if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True)