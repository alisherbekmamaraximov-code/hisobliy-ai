import json
import re

import google.generativeai as genai

from config import GEMINI_API_KEY
from data.categories import (
    VALID_CATEGORIES,
    CATEGORIES_LIST
)

from utils.logger import logger

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_expense(text=None, audio_data=None):

    prompt = f"""
    Ты — AI бухгалтер.

    Тебе нужно определить:

    1. category
    2. amount
    3. comment

    Категории:
    {CATEGORIES_LIST}

    Правила:

    - Если пользователь говорит:
     "50 тысяч"
     "50к"
     "50 минг"
     → это 50000

    - Если сумма маленькая и выглядит нереалистично:
     "100"
     "50"
     но речь о покупке еды/вещей
     → скорее всего пользователь имел в виду тысячи.

     - "мышка", "клавиатура", "наушники"
     → Дом, хоз товары и покупки

     - "обед", "поел", "пообедал"
    → Кафе и Рестораны

    Ответ только JSON:

    {{
        "category": "Категория",
        "amount": число,
        "comment": "Описание"
    }}
    """

    contents = [prompt]

    if text:
        contents.append(f"Расход: {text}")

    if audio_data:
        contents.append({
            "mime_type": "audio/ogg",
            "data": audio_data
        })

    try:
        response = model.generate_content(
            contents,
            generation_config={
                "response_mime_type": "application/json"
            }
        )

        raw_text = response.text.strip()

        json_match = re.search(r'\{.*\}', raw_text, re.DOTALL)

        clean_text = json_match.group(0)

        data = json.loads(clean_text)

        category = data.get("category", "Прочее")
        amount = int(data.get("amount", 0))
        comment = data.get("comment", "Без описания")

        if category not in VALID_CATEGORIES:
            category = "Прочее"

        return category, amount, comment

    except Exception as e:
        logger.error(f"Ошибка Gemini: {e}")
        return "Прочее", 0, "Ошибка анализа"