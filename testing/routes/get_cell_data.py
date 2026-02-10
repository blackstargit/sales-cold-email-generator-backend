import os
from flask import jsonify
from ...modules.get_cell_data import get_cell_data
from ...modules.slice_after_value import slice_after_value



# reads notebook for icebreakers
@app.route("/get_cell_data", methods=["GET"])
def get_cell( linkedin_urls):
    global final_result

    cell_index = 2
    notebook_path = "output.ipynb"
    path = os.path.join(os.path.dirname(__file__), notebook_path)

    data = get_cell_data(path, cell_index)

    if isinstance(data, str):
        # print("data", data)
        final_result = data.split("\n")

        sliced_data = slice_after_value(final_result, linkedin_urls)
        return jsonify({"message": sliced_data})

    else:
        final_result = jsonify({"output": data})
        return jsonify({"cell_data": data})
