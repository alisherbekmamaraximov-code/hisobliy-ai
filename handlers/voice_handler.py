from services.gemini_service import analyze_expense
from handlers.process_result import process_expense_result

def register_voice_handler(bot, user_sessions):

    @bot.message_handler(content_types=['voice'])
    def handle_voice(message):

        waiting = bot.reply_to(
            message,
            "🎤 Обрабатываю голос..."
        )

        try:
            file_info = bot.get_file(
                message.voice.file_id
            )

            downloaded = bot.download_file(
                file_info.file_path
            )

            category, amount, comment = analyze_expense(
                audio_data=downloaded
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

        except Exception as e:
            bot.reply_to(
                message,
                f"Ошибка: {e}"
            )