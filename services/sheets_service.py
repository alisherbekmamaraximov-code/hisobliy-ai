import datetime

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

from config import KEY_FILE, SPREADSHEET_ID
from utils.logger import logger

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

creds = Credentials.from_service_account_file(
    KEY_FILE,
    scopes=SCOPES
)

service = build(
    'sheets',
    'v4',
    credentials=creds
)

def append_expense(
    user_name: str,
    category: str,
    amount: int,
    comment: str
) -> bool:

    try:
        now = datetime.datetime.now()

        row = [[
            now.strftime("%d.%m.%Y %H:%M:%S"),
            category,
            amount,
            comment,
            user_name
        ]]

        body = {"values": row}

        service.spreadsheets().values().append(
            spreadsheetId=SPREADSHEET_ID,
            range="Расходы!A:E",
            valueInputOption="USER_ENTERED",
            body=body
        ).execute()

        logger.info("Расход записан")

        return True

    except Exception as e:
        import traceback

        logger.error(traceback.format_exc())
        return False