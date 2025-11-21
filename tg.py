import telebot
import random
bot = telebot.TeleBot("7614159317:AAGzuib8t8vGms5_IId8zG1P9AkX4es0tW4")


son = random.randint(1,10)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Assalomu alaykum botka xush kelibsiz")

@bot.message_handler(commands=["game"])
def oyna(message):
    global son
    son = random.randint(1,10)
    bot.reply_to(message, "Kompyuter 1 dan 10 gacha son o'yladi. Taxminingizni kiriting")

@bot.message_handler(func=lambda m: m.text.isdigit())
def tahmin(message):
    user = int(message.text)
    global son
    if user == son:
        bot.reply_to(message, "Tabriklaymiz! Siz topdingiz")
        son = random.randint(1,10)
    else:
        bot.reply_to(message, "Notog'ri! Yana urinib koring")

bot.infinity_polling()

