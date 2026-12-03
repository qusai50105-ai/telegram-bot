import telebot
import os

TOKEN = "9159252092:AAG2wtCduK4S7Y4_5afzeshHeHsXtIlJcGA"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "Welcome! Bot is working.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.send_message(message.chat.id, "Message received!")

print("Bot is running...")
bot.infinity_polling()
