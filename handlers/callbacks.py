from services.sheets_service import append_expense

def register_callbacks(bot, user_sessions):

    @bot.callback_query_handler(func=lambda call: True)
    def callbacks(call):

        user_id = call.from_user.id

        if user_id not in user_sessions:
            return

        session = user_sessions[user_id]

        if call.data == "confirm":

            success = append_expense(
                session["user_name"],
                session["category"],
                session["amount"],
                session["comment"]
            )

            if success:
                bot.edit_message_text(
                    "✅ Расход сохранен",
                    call.message.chat.id,
                    call.message.message_id
                )
            else:
                bot.edit_message_text(
                    "❌ Ошибка записи",
                    call.message.chat.id,
                    call.message.message_id
                )

            del user_sessions[user_id]

        elif call.data == "cancel":

            del user_sessions[user_id]

            bot.edit_message_text(
                "❌ Отменено",
                call.message.chat.id,
                call.message.message_id
            )