import gspread
import os
import requests

from flask import Flask, request, jsonify
from google.oauth2.service_account import Credentials
from flask_cors import CORS

from modules.create_file import update_json_file
from modules.read_json_file import read_json_file
from modules.increment_alphabet import increment_alphabet
from modules.slice_after_value import slice_after_value
from modules.check_permission import check_editor_access
from modules.check_column_name import check_linkedin_column
from modules.add_color_to_row import set_column_color
from modules.llama import get_answer
from modules.find_empty_col import check_column_and_continue

from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  # Enable CORS for all routes

sheets_id = {}
scrapped_data = {}
sh_range = {}
linkedin_urls = {}
final_result = {}


SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "credentials/credentials.json")
SAMPLE_SPREADSHEET_ID = os.getenv("SAMPLE_SPREADSHEET_ID")
SCOPES = os.getenv("SCOPES").split(",")
APP_SCRIPT_URL = os.getenv("APP_SCRIPT_URL")


def cred(spreadsheet_id, scopes):
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=scopes)
    client = gspread.authorize(creds)

    workbook = client.open_by_key(spreadsheet_id)
    sheet = workbook.sheet1

    return sheet


@app.route("/api/proxy", methods=["GET"])
def proxy_request():
    try:
        # Forward the request to the Google Apps Script
        response = requests.post(
            APP_SCRIPT_URL,
            json=request.json,  # Forward JSON body
            headers={
                "Content-Type": "application/json",
                # Include any additional headers required by your Apps Script
            },
        )

        print("response", response.json())
        # Return the response from Google Apps Script
        return jsonify(response.json()), response.status_code
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": "Internal Server Error"}), 500


# gets spreadsheet id of the google sheets
@app.route("/receive_id", methods=["POST"])
def receive_data():
    global sheets_id

    sheets_id = request.json  # Get JSON data from the request
    # check_editor_access(sheets_id)
    print("sheets_id", sheets_id)
    if not isinstance(sheets_id, dict):
        return jsonify({"error": "Invalid data format, expected JSON object"}), 400

    return jsonify(
        {"message": "Data received successfully", "received_data": sheets_id}
    )


@app.route("/check/login_info", methods=["GET"])
def login():

    result = request.json  # Get JSON data from the request
    # check_editor_access(sheets_id)
    print("sheets_id", result)
    if result:
        return (
            jsonify({"message": "Data received successfully", "received_data": result}),
            200,
        )


@app.route("/check/linkedin_col", methods=["POST"])
def check_linkedin_col():

    id = sheets_id.get("spreadsheet_id", "1Yu85oE1xoacPtG9n_bupkWCp2fgFB5RSjVhHxmZMEls")
    linkedin_col = check_linkedin_column(id)

    return jsonify({"linkedin_col": linkedin_col}), 200


@app.route("/check/editor_access", methods=["POST"])
def editor_access():

    id = sheets_id.get("spreadsheet_id", "1Yu85oE1xoacPtG9n_bupkWCp2fgFB5RSjVhHxmZMEls")
    access = check_editor_access(id)

    return jsonify({"access": access}), 200


@app.route("/data/range", methods=["POST"])
def receive_range():
    global sh_range

    sheet_range = request.json
    sh_range = sheet_range

    print("sh_range", sh_range)
    return jsonify({"sheet_range": sheet_range}), 200


# reads google sheets for linkeding urls of the users
@app.route("/read_sheet", methods=["GET"])
def read_sheet():
    global linkedin_urls

    spreadsheet_id = sheets_id.get("spreadsheet_id")
    url_row = int(sh_range.get("urlRow"))

    sheet = cred(spreadsheet_id=spreadsheet_id, scopes=SCOPES)

    values_list = sheet.col_values(url_row)
    values_list.pop(0)

    is_url = all("https://www.linkedin.com/in" in s for s in values_list)

    if not is_url:
        print("The column does not contain linkeidn urls")
        print("ensure all urls are in the fomat 'https://www.linkedin.com/in/xxx")
        st = "The column does not contain linkeidn urls, ensure all urls are in the fomat 'https://www.linkedin.com/in/xxx"
        return jsonify({"status": "error", "error": st}), 500

    # Ensure start and end are integers
    start_index = int(sh_range.get("start", 0))
    end_index = int(sh_range.get("end", len(values_list)))
    linkedin_urls = values_list[start_index - 1 : end_index]

    return linkedin_urls


# sends urls to frontend from google sheets
@app.route("/send_urls", methods=["POST"])
def send_urls():
    try:
        response = requests.get("http://localhost:3001/read_sheet", timeout=10)
        response.raise_for_status()

        result = response.json()

        return jsonify({"status": "success", "linkedin_urls": result}), 200

    except requests.RequestException as e:
        return jsonify({"Request error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# receives refined scrapped data from the frontend and saves it into local user_profiles.json file
# endpoint in apifyScrapper.js && Result.jsx
@app.route("/api/receiveScrappedData", methods=["POST"])
def receive_scrapped_data():
    global scrapped_data
    scrapped_data = request.json

    file_path = "assets\\user_profiles.json"
    path = os.path.join(os.path.dirname(__file__), file_path)

    print("scrapped data", scrapped_data)
    update_json_file(file_path=path, new_data=scrapped_data)

    return jsonify(
        {
            "message": "Data received successfully",
            "received_scrapped_data": scrapped_data,
        }
    )


@app.route("/get_result_data", methods=["GET"])
def get_result_data():

    data = get_answer()

    if isinstance(data, str):
        final_result = data.split("\n")

        sliced_data = slice_after_value(final_result, linkedin_urls)

        return jsonify({"message": sliced_data})

    else:
        return jsonify({"cell_data": data})


# updates google sheets with results
@app.route("/update_sheet", methods=["GET"])
def update_sheet():

    color = {
        "red": 0.96,  # Full red
        "green": 0.8,  # Slightly less green
        "blue": 0.8,  # No blue
    }

    heading_color = {
        "red": 0.9,  # Full red
        "green": 0.72,  # Slightly less green
        "blue": 0.60,  # No blue
    }

    spreadsheet_id = sheets_id.get("spreadsheet_id", SAMPLE_SPREADSHEET_ID)
    start_index = int(sh_range.get("start", 1)) + 1

    url_row = int(sh_range.get("urlRow", 2))
    sheet = cred(spreadsheet_id=spreadsheet_id, scopes=SCOPES)
    start_col = check_column_and_continue(
        column_letter=url_row, worksheet=sheet
    )

    print("start_col", start_col)
    response = requests.get("http://localhost:3001/get_result_data", timeout=3000)
    response.raise_for_status()

    response = response.json()
    # print("response:", response)
    data = response["message"]

    sheet_id = sheet._properties["sheetId"]
    print("sheet_id:", sheet_id)

    start_letter = chr(64 + url_row)
    i = 0
    for value in data:
        print("inside value:", value)

        edit_value = value.get("data", [])

        num = url_row
        count = url_row
        start_letter = start_col

        if i < 1:
            for text in enumerate(edit_value):
                set_column_color(
                    sheet_id=sheet_id,
                    column_index=count,
                    color=heading_color,
                    row_index=1,
                    spreadsheet_id=spreadsheet_id,
                )
                i = 1
                count = count + 1

        print("row:", start_letter, start_index)

        for text in enumerate(edit_value):

            start_letter = increment_alphabet(start_letter, 1)
            cell = start_letter + str(start_index)
            print(cell, "text", text[1])

            sheet.update_acell(cell, text[1])

            set_column_color(
                sheet_id=sheet_id,
                column_index=num,
                color=color,
                row_index=start_index,
                spreadsheet_id=spreadsheet_id,
            )
            num = num + 1
        start_index = int(start_index) + 1

    return jsonify({"status": "successful", "data": response})


@app.route("/generic/update_sheet", methods=["GET"])
def update_sheet_with_generic():

    color = {
        "red": 0.96,  # Full red
        "green": 0.8,  # Slightly less green
        "blue": 0.8,  # No blue
    }

    heading_color = {
        "red": 0.902,  # Full red
        "green": 0.72156,  # Slightly less green
        "blue": 0.686,  # No blue
    }

    spreadsheet_id = sheets_id.get("spreadsheet_id")
    sheet = cred(spreadsheet_id=spreadsheet_id, scopes=SCOPES)

    generic_path = "assets\\generic_icebreakers.json"
    path = os.path.join(os.path.dirname(__file__), generic_path)

    data = read_json_file(path)

    sheet = cred(spreadsheet_id=spreadsheet_id, scopes=SCOPES)
    sheet_id = sheet._properties["sheetId"]

    start_index = int(sh_range.get("start", 1))
    end_index = int(sh_range.get("end", 5))
    url_row = int(sh_range.get("urlRow", 5))

    loc_range = end_index - start_index + 1
    col = int(sh_range.get("start"))

    min_len = min(len(data), loc_range)
    i = 0

    for value in enumerate(data[0:min_len]):

        icebreakers = [
            value[1].get("about", ""),
            value[1].get("education", ""),
            value[1].get("experience", ""),
            value[1].get("hobbies", ""),
            value[1].get("location", ""),
        ]
        print("icebreakers:", icebreakers)

        col = col + 1
        start_letter = chr(64 + url_row)
        num = url_row
        count = url_row

        if i < 1:
            for icebreaker in icebreakers:
                set_column_color(
                    sheet_id=sheet_id,
                    column_index=count,
                    color=heading_color,
                    row_index=1,
                    spreadsheet_id=spreadsheet_id,
                )
                i = 1
                count = count + 1

        for icebreaker in icebreakers:
            start_letter = increment_alphabet(start_letter, 1)
            cell = start_letter + str(col)

            print("icebreaker", cell, icebreaker)

            sheet.update_acell(cell, icebreaker)
            set_column_color(
                sheet_id=sheet_id,
                column_index=num,
                color=color,
                row_index=col,
                spreadsheet_id=spreadsheet_id,
            )
            num = num + 1

    return jsonify({"status": "successful"}), 200


@app.route("/generic/icebreakers", methods=["POST"])
def send_generic_result():

    print("Running Generic Icebreakers")
    # response = requests.get(
    #     "http://localhost:3001/generic/update_sheet",
    #     timeout=100,
    # )
    # response.raise_for_status()
    return jsonify({"status": "successful"}), 200


# sends icebreakers to front end
# endpoint in Result.jsx
@app.route("/result", methods=["POST"])
def send_result():
    try:
        row = int(sh_range.get("start"))

        response = requests.get(
            "http://localhost:3001/update_sheet/" + str(row), timeout=100
        )
        response.raise_for_status()

        print("response from for update loop", response.json())

        return jsonify({"status": "successful"}), 200
        # return jsonify(response.json())  # Return the JSON data from the response
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(port=3001)
