import dropbox
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Initialize Dropbox client with access token
ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
dbx = dropbox.Dropbox(ACCESS_TOKEN)

# Dropbox file path and local file path
dropbox_file_path = '/user_profiles.json'
local_file_path = './assets/user_profiles.json'

# Download the file
metadata, res = dbx.files_download(dropbox_file_path)
with open(local_file_path, 'wb') as f:
    f.write(res.content)

print('File downloaded successfully!')
