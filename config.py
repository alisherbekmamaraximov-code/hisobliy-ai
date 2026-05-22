from dotenv import load_dotenv
import os

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

KEY_FILE = "credentials/budget-bot-key.json"

if not TELEGRAM_TOKEN:
    raise ValueError("Нет TELEGRAM_TOKEN")

if not GEMINI_API_KEY:
    raise ValueError("Нет GEMINI_API_KEY")

if not SPREADSHEET_ID:
    raise ValueError("Нет SPREADSHEET_ID")