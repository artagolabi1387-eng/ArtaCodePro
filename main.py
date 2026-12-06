
import os
import threading
from flask import Flask
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "ArtaCodePro Bot is Running!"

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = InlineKeyboardMarkup()

    button = InlineKeyboardButton(
        text="❤️ باز کردن سورپرایز",
        url="https://euphonious-croissant-03d596.netlify.app"
    )

    keyboard.add(button)

    bot.send_message(
        message.chat.id,
        "سلام! یه سورپرایز کوچولو برات آماده شده ❤️",
        reply_markup=keyboard
    )

def run_bot():
    bot.infinity_polling(skip_pending=True)

threading.Thread(target=run_bot, daemon=True).start()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
        )
  
