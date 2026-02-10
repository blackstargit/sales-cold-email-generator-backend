import os
import json

async def file_exists(file_path):
    return os.path.exists(file_path)

# def update_json_file(file_path, new_data):
#     try:
#         file_exists_flag = file_exists(file_path)
#         if file_exists_flag:
#             # File exists, read and merge data
#             with open(file_path, 'r', encoding='utf-8') as file:
#                 existing_data = json.load(file)

#             # Create a set of existing names for quick lookup
#             existing_urls = {profile['url'] for profile in existing_data}

#             # Filter out new profiles that already exist
#             unique_new_data = [profile for profile in new_data if profile['url'] not in existing_urls]

#             if unique_new_data:
#                 # Merge and write updated data if there are new unique profiles
#                 updated_data = existing_data + unique_new_data
#                 with open(file_path, 'w', encoding='utf-8') as file:
#                     json.dump(updated_data, file, indent=4)
#                 print(f"JSON file updated at {file_path}")
#             else:
#                 print("No new unique profiles to add.")
#         else:
#             # File does not exist, create and write new data
#         with open(file_path, 'w', encoding='utf-8') as file:
#             json.dump(new_data, file, indent=4)
#         print(f"JSON file created at {file_path}")

#     except Exception as e:
#         print("Error updating JSON file:", e)

def update_json_file(file_path, new_data):
    print("data from update", new_data)
    with open(file_path, "w", encoding="utf-8") as json_file:
        json.dump(new_data, json_file, indent=4)
