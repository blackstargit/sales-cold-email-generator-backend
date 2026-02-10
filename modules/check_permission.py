#  have to add client_email from oauth which is a whole another problem

import os

from typing import Any
from google.oauth2 import service_account
from googleapiclient.discovery import build

SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "..\\credentials.json")
# Scopes required for accessing Google Drive
SCOPES = ["https://www.googleapis.com/auth/drive"]

# Create credentials using the service account file
credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES
)

# Initialize the Drive API client
drive_service: Any = build("drive", "v3", credentials=credentials)


def check_editor_access(file_id):
    try:
        # Get the list of permissions for the file
        response = (
            drive_service.permissions()  # pylint: disable=no-member
            .list(fileId=file_id, fields="permissions(id, type, role, emailAddress)")
            .execute()
        )

        permissions = response.get("permissions", [])

        # Check if the service account has editor access
        has_editor_access = any(
            permission["emailAddress"] == credentials.service_account_email
            and permission["role"] == "writer"
            for permission in permissions
        )

        if has_editor_access:
            print("Service account has editor access.")
            return True
        else:
            print("Service account does not have editor access.")
            return False

    except Exception as e:
        print(f"Error checking permissions: {e}")
