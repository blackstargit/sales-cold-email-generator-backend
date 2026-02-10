import os

from flask import jsonify
from modules.read_json_file import read_json_file

# check whether to scrapp data
def check(linkedin_url):
    file_path = "..\\assets\\user_profiles.json"
    path = os.path.join(os.path.dirname(__file__),file_path)

    json_scrapped_data = read_json_file(file_path=path)

    # Extract URLs
    urls = [item['url'] for item in json_scrapped_data if 'url' in item]

    unique_urls = [url for url in linkedin_url if url not in urls]
    
    if not unique_urls:
        return jsonify({"status":"successful"})
    
    return jsonify(unique_urls), 200
