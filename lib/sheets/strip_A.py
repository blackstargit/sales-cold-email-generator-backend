import gspread
import os
from google.oauth2.service_account import Credentials

from dotenv import load_dotenv

load_dotenv()

SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), 'credentials.json')

scopes = os.getenv("SCOPES").split(",")

creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=scopes)
client = gspread.authorize(creds)

# SERVICE_ACCOUNT_FILE = 'token.json'
sheet_id = os.getenv("SAMPLE_SPREADSHEET_ID")
workbook = client.open_by_key(sheet_id)

values_list = workbook.sheet1.col_values(2)
values_list.pop(0)
print(values_list)
