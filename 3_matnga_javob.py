# 3-misol: yozilgan so'zga qarab javob berish
import telebot

bot = telebot.TeleBot("TOKEN")


@bot.message_handler(content_types=["text"])
def javob(message):
    matn = message.text.lower()
    if matn == "salom":
        bot.reply_to(message, "Va alaykum assalom!")
    else:
        if matn == "qalaysan":
            bot.reply_to(message, "Yaxshi, rahmat!")
        else:
            bot.reply_to(message, "Bu so'zni hali bilmayman")


bot.infinity_polling()
