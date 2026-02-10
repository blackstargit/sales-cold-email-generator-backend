import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient import errors
from googleapiclient.discovery import build

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/script.projects"]
PATH = os.path.dirname(__file__)
# SERVICE_ACCOUNT_FILE = os.path.join(  
#     os.path.dirname(__file__), "\\creds\\credentials.json"
# ) 
SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "credentials/credentials.json")
TOKEN_FILE = os.path.join(os.path.dirname(__file__), "credentials/token.json")

print("service", SERVICE_ACCOUNT_FILE)

SAMPLE_SPREADSHEET_ID = os.getenv("SAMPLE_SPREADSHEET_ID")
APP_SCRIPT_URL = os.getenv("APP_SCRIPT_URL")

SAMPLE_CODE = """
function helloWorld() {
  console.log("Hello, world!");
}
""".strip()


SAMPLE_MANIFEST = """
{
  "timeZone": "America/New_York",
  "exceptionLogging": "CLOUD"
}
""".strip()


def main():
    """Calls the Apps Script API."""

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
        service = build("script", "v1", credentials=creds)

        # Call the Apps Script API
        # Create a new project
        request = {"title": "My Script"}
        response = (
            service.projects().create(body=request).execute() # pylint: disable=E1101
        ) 

        # Upload two files to the project
        request = {
            "files": [
                {"name": "hello", "type": "SERVER_JS", "source": SAMPLE_CODE},
                {
                    "name": "appsscript",
                    "type": "JSON",
                    "source": SAMPLE_MANIFEST,
                },
            ]
        }
        response = (
            service.projects()  # pylint: disable=E1101
            .updateContent(body=request, scriptId=response["scriptId"])
            .execute()
        )
        print("response", response.scriptId)
        print("https://script.google.com/d/" + response["scriptId"] + "/edit")
    except errors.HttpError as error:
        # The API encountered a problem.
        print(error.content)


if __name__ == "__main__":
    main()
