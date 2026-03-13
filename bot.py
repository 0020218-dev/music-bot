import telebot

bot = telebot.TeleBot("8749483573:AAGYByTFO9ArnI7VjThtF6KcRbTBeBpoLws")

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я принимаю заказы на музыку!")

@bot.message_handler(func=lambda message: True)
def handle(message):
    bot.send_message(message.chat.id, "Ваш заказ принят! Я скоро создам музыку.")

bot.polling(none_stop=True)
