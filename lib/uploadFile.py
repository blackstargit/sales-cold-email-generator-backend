import dropbox
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize Dropbox client with access token
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
dbx = dropbox.Dropbox(ACCESS_TOKEN)

# File path and Dropbox path
local_file_path = './assets/user_profiles.json'
dropbox_file_path = '/user_profiles.json'

# Upload the file
with open(local_file_path, 'rb') as f:
    dbx.files_upload(f.read(), dropbox_file_path)

print('File uploaded successfully!')
