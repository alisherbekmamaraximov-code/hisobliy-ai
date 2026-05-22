from telebot import types

from services.gemini_service import analyze_expense
from services.sheets_service import append_expense
from handlers.process_result import process_expense_result

user_sessions = {}

def register_text_handler(bot):

    @bot.message_handler(content_types=['text'])
    def handle_text(message):

        waiting = bot.reply_to(
            message,
            "🤖 Анализирую..."
        )

        category, amount, comment = analyze_expense(
            text=message.text
        )

        bot.delete_message(
            message.chat.id,
            waiting.message_id
        )

        if amount == 0:
            bot.reply_to(
                message,
                "❌ Не удалось распознать сумму."
            )
            return

        process_expense_result(
            bot,
            message,
            user_sessions,
            category,
            amount,
            comment
        )

        markup = types.InlineKeyboardMarkup()

        confirm = types.InlineKeyboardButton(
            "✅ Записать",
            callback_data="confirm"
        )

        cancel = types.InlineKeyboardButton(
            "❌ Отмена",
            callback_data="cancel"
        )

        markup.add(confirm, cancel)

        text = (
            f"💰 {amount:,} сум\n"
            f"📁 {category}\n"
            f"📝 {comment}"
        )

        bot.send_message(
            message.chat.id,
            text,
            reply_markup=markup
        )

    return user_sessions