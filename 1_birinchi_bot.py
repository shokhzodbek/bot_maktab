# 1-misol: birinchi bot — yozganingizni qaytaradi
import telebot

bot = telebot.TeleBot("TOKEN")   # BotFather bergan token


@bot.message_handler(commands=["start"])
def salom(message):
    bot.send_message(message.chat.id, "Salom! Men birinchi botman.")


@bot.message_handler(content_types=["text"])
def takrorla(message):
    bot.send_message(message.chat.id, "Siz yozdingiz: " + message.text)


print("Bot ishga tushdi...")
bot.infinity_polling()
