import gspread
import os

from google.oauth2.service_account import Credentials


# Define the scope
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive",
]


def check_linkedin_column(spreadsheet_id):
    SERVICE_ACCOUNT_FILE = os.path.join(
        os.path.dirname(__file__), "..\\credentials.json"
    )

    # Add credentials
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=scope)
    client = gspread.authorize(creds)

    # Open the spreadsheet by its name or URL
    sheet = client.open_by_key(spreadsheet_id)

    # Check if the 'LinkedIn' column exists
    headers = sheet.sheet1.row_values(1)  # Get the first row as headers

    normalized_headers = [text.lower() for text in headers]

    # # Check if any header contains the word "linkedin"
    # if any("linkedin" in header for header in normalized_headers):
    #     linkedin_column_index = normalized_headers.index("linkedin") + 1  # 1-based indexing

    linkedin_column_index = next(
        (
            i
            for i, header in enumerate(normalized_headers)
            if "linkedin" in header.lower()
        ),
        None,
    )

    # If found, adjust for 1-based indexing
    if linkedin_column_index is not None:
        linkedin_column_index += 1

        # Get all values in the LinkedIn column, skipping the header row
        linkedin_urls = sheet.sheet1.col_values(linkedin_column_index)[1:]
        print("linkedin_urls", linkedin_urls)

        # Check if all LinkedIn URLs are valid
        for url in linkedin_urls:
            if not url.startswith("https://www.linkedin.com/in/"):
                return False
        return True
    return False
