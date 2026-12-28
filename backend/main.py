import json
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = "9101227262:AAH4AUEVJWfrKu7Lcp5qwuy7-FhPDQ09rxA" 
WEBAPP_URL = "https://n1bls.github.io/cryptohelper/"  # Replace with your actual web app URL

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton(text="Открыть калькулятор", web_app=WebAppInfo(url=WEBAPP_URL)))
    bot.send_message(message.chat.id, "Нажми кнопку ниже, чтобы открыть приложение:", reply_markup=kb)

@bot.message_handler(content_types=["web_app_data"])
def handle_webapp_data(message):
    data = json.loads(message.web_app_data.data)
    bot.send_message(message.chat.id, f"Получено из Mini App:\n`{data}`", parse_mode="Markdown")

bot.infinity_polling()