import json

def load_user_profiles(file_path):
    with open(file_path, 'r') as file:
        user_profiles = json.load(file)
    return user_profiles

# Load user profiles and store them in a variable
file_path = './assets/user_profiles.json'
user_profiles = load_user_profiles(file_path)