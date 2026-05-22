import telebot

from config import TELEGRAM_TOKEN

from handlers.start import register_start_handler
from handlers.text_handler import register_text_handler
from handlers.voice_handler import register_voice_handler
from handlers.callbacks import register_callbacks

from utils.logger import logger

bot = telebot.TeleBot(TELEGRAM_TOKEN)

register_start_handler(bot)

user_sessions = register_text_handler(bot)

register_voice_handler(bot, user_sessions)

register_callbacks(bot, user_sessions)

logger.info("Бот запущен")

bot.delete_webhook(drop_pending_updates=True)

bot.infinity_polling()