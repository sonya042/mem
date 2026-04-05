import telebot
from config import TOKEN
import random
import os

bot=telebot.TeleBot(TOKEN)

RARITY = {'mem1.jpg': 50, 'mem2.png': 20}

@bot.message_handler(commands=['mem'])
def send_mem(message):
    files = os.listdir('images')
    random_img = random.choices(files, weights=[RARITY.get(f, 10) for f in files], k=1)[0]
    with open(f'images/{random_img}', 'rb') as f:
        bot.send_photo(message.chat.id, f) 

bot.infinity_polling()
