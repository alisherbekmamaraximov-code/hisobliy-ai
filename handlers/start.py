from telebot import TeleBot

def register_start_handler(bot: TeleBot):

    @bot.message_handler(commands=['start'])
    def start(message):

        text = (
            "👋 Привет!\n\n"
            "Я Hisobliy AI.\n\n"
            "Отправь расход текстом или голосом."
        )

        bot.reply_to(message, text)