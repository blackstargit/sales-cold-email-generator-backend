import os
from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials

from dotenv import load_dotenv

load_dotenv()

SAMPLE_SPREADSHEET_ID = os.getenv("SAMPLE_SPREADSHEET_ID")
SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "..\\credentials.json")
SCOPES = os.getenv("SCOPES").split(",")


def set_column_color(sheet_id, column_index, color, row_index, spreadsheet_id):
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)

    # Build the service to interact with Google Sheets API
    service = build("sheets", "v4", credentials=creds)  # type: Resource

    # Prepare the request
    requests = [
        {
            "updateCells": {
                "range": {
                    "sheetId": str(sheet_id),
                    "startRowIndex": row_index - 1,  # Start row index (0-based)
                    "endRowIndex": row_index,  # End row index (exclusive, 0-based)
                    "startColumnIndex": column_index,
                    "endColumnIndex": column_index + 1,
                },
                "rows": [
                    {"values": [{"userEnteredFormat": {"backgroundColor": color}}]}
                ],
                "fields": "userEnteredFormat.backgroundColor",
            }
        }
    ]

    body = {"requests": requests}

    # Execute the request
    response = (
        service.spreadsheets()  # pylint: disable=no-member
        .batchUpdate(spreadsheetId=spreadsheet_id, body=body)
        .execute()
    )

    return response
