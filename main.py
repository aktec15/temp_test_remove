import telebot
import random

bot = telebot.TeleBot(YOUR_BOT_TOKEN)

choices = ['камень', 'ножницы', 'бумага']
bot_choice = random.choice(choices)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Добро пожаловать в игру 'Камень, ножницы, бумага'! Отправь /play, чтобы начать игру.")

@bot.message_handler(commands=['play'])
def play_game(message):
    bot.reply_to(message, "Давай сыграем в 'Камень, ножницы, бумага'. Выбери один из вариантов: камень, ножницы, бумага.")
    bot.register_next_step_handler(message,make_choice)

@bot.message_handler(func=lambda message: True)
def make_choice(message):

    player_choice = message.text
    if player_choice == bot_choice:
        bot.reply_to(message, f"Ничья! Я выбрал {bot_choice}.")
    elif (player_choice=="камень" and bot_choice=="ножницы") or (player_choice=="ножницы" and bot_choice=="бумага") or (player_choice=="бумага" and bot_choice=="камень"):
        bot.reply_to(message, f"Поздравляю! Ты выиграл! Я выбрал {bot_choice}.")

    else:
        bot.reply_to(message, f"Ты проиграл! Я выбрал {bot_choice}.")

bot.polling()
