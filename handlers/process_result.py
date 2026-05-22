from telebot import types

def process_expense_result(
    bot,
    message,
    user_sessions,
    category,
    amount,
    comment
):

    user_sessions[message.from_user.id] = {
        "category": category,
        "amount": amount,
        "comment": comment,
        "user_name": message.from_user.first_name
    }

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
        f"📝 {comment}\n\n"
        f"Записать в таблицу?"
    )

    bot.send_message(
        message.chat.id,
        text,
        reply_markup=markup
    )