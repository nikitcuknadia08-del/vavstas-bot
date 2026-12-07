
import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

CHANNEL = "https://t.me/+Eh9H2MVuXs04MzNi"

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = types.InlineKeyboardMarkup()
    button = types.InlineKeyboardButton(
        "🚀 Перейти в канал",
        url=CHANNEL
    )
    keyboard.add(button)

    bot.send_message(
        message.chat.id,
        "🎉 Добро пожаловать!\n\n"
        "Нажми кнопку ниже, чтобы перейти в наш канал 👇",
        reply_markup=keyboard
    )

bot.infinity_polling()
