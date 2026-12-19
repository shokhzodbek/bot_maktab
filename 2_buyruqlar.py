# 2-misol: buyruqlar — /start, /help, /info
import telebot

bot = telebot.TeleBot("TOKEN")


@bot.message_handler(commands=["start"])
def start(message):
    ism = message.from_user.first_name
    bot.send_message(message.chat.id, "Salom, " + ism + "! Yordam: /help")


@bot.message_handler(commands=["help"])
def yordam(message):
    bot.send_message(message.chat.id, "Buyruqlar: /start, /help, /info")


@bot.message_handler(commands=["info"])
def info(message):
    bot.send_message(message.chat.id, "Bu bot Python'da yozilgan.")


bot.infinity_polling()
