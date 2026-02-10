import requests
from flask import jsonify

# sends icebreakers to front end
# endpoint in Result.jsx
@app.route("/result", methods=["POST"])
def send_result(sh_range):
    try:

        run_nb = requests.get("http://localhost:3001/run_notebook", timeout=200)
        run_nb.raise_for_status()  # Check if the request was successful
        print("run_nb", run_nb.json())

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
