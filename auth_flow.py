import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

# If modifying these SCOPES, delete the file token.json.
SCOPES = os.getenv("SCOPES").split(",")

# The ID and range of the spreadsheet.
SPREADSHEET_ID = os.getenv("SAMPLE_SPREADSHEET_ID")
RANGE_NAME = os.getenv("SAMPLE_RANGE_NAME")

SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "credentials/credentials.json")
TOKEN_FILE = os.path.join(os.path.dirname(__file__), "credentials/token.json")


def main():
    """Shows basic usage of the Sheets API.
    Prints values from a sample spreadsheet.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists(TOKEN_FILE):
        print("exists path")
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        print("not exists path")
        
        if creds and creds.expired and creds.refresh_token:
            print("refresh not exist path")
            creds.refresh(Request())
        else:
            print("not refresh not exist path")

            flow = InstalledAppFlow.from_client_secrets_file(
                SERVICE_ACCOUNT_FILE, SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    try:
        service = build("sheets", "v4", credentials=creds)

        # Call the Sheets API
        sheet = service.spreadsheets()  # pylint: disable=E1101

        result = (
            sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=RANGE_NAME).execute()
        )
        values = result.get("values", [])

        if not values:
            print("No data found.")
        else:
            print("Data from Google Sheets:")
            for row in values:
                print(row)

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
