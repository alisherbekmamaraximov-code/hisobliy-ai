import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

# Получаем строку с ID, разбиваем по запятым и превращаем в список чисел
# Если ALLOWED_USERS пустой, список будет пустым
allowed_users_str = os.getenv("ALLOWED_USERS", "")
ALLOWED_USERS = [
    int(uid.strip()) 
    for uid in allowed_users_str.split(",") 
    if uid.strip().isdigit()
]

def is_user_allowed(user_id: int) -> bool:
    """
    Проверяет, есть ли ID пользователя в белом списке.
    Если список ALLOWED_USERS пуст, можно временно пускать всех (для тестов), 
    либо строго блокировать. Сейчас сделаем строгую блокировку.
    """
    if not ALLOWED_USERS:
        print("⚠️ Внимание: Список ALLOWED_USERS пуст! Бот никого не пустит.")
        return False
        
    return user_id in ALLOWED_USERS