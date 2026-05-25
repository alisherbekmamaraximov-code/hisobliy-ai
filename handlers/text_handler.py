from services.gemini_service import analyze_expense
from handlers.process_result import process_expense_result
from utils.auth import is_user_allowed

user_sessions = {}

def register_text_handler(bot):

    @bot.message_handler(content_types=['text'])
    def handle_text(message):
        user_id = message.from_user.id
        
        # 🛑 ПРОВЕРКА ДОСТУПА
        if not is_user_allowed(user_id):
            bot.reply_to(message, "⛔ Извините, но у вас нет доступа к этому боту.")
            return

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

        # Вызываем универсальный обработчик (он сам отправит сообщение с кнопками)
        process_expense_result(
            bot,
            message,
            user_sessions,
            category,
            amount,
            comment
        )

    return user_sessions