from random import choice
import telebot

bot = telebot.TeleBot(сюда токен надо )

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"🚗 Машина: {self.brand}, цвет: {self.color}"


@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)


@bot.message_handler(commands=['car'])
def car_handler(message):
    # Получаем аргументы после команды: /car красный Ferrari
    args = telebot.util.extract_arguments(message.text).split()

    if len(args) < 2:
        bot.reply_to(
            message,
            "Используй так: /car <цвет> <марка>\n"
            "Например: /car красный Ferrari"
        )
        return

    color = args[0]
    brand = " ".join(args[1:])

    car = Car(color, brand)
    bot.reply_to(message, car.info())
