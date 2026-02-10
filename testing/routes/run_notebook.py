import os
import nbformat

from flask import jsonify
from nbconvert.preprocessors import ExecutePreprocessor


# runs notebook to get icebreakers
@app.route("/run_notebook", methods=["GET"])
def run_notebook():
    notebook_path = os.path.join(os.path.dirname(__file__), "llama.ipynb")
    output_path = os.path.join(os.path.dirname(__file__), "output.ipynb")

    try:
        # Load the notebook
        with open(notebook_path, "r", encoding="utf-8") as notebook_file:
            notebook_content = nbformat.read(notebook_file, as_version=4)

        # Create an ExecutePreprocessor instance
        ep = ExecutePreprocessor(timeout=100000, kernel_name="python3")

        # Execute the notebook
        ep.preprocess(
            notebook_content, {"metadata": {"path": os.path.dirname(notebook_path)}}
        )

        # Save the executed notebook
        with open(output_path, "w", encoding="utf-8") as output_file:
            nbformat.write(notebook_content, output_file)

        print("Notebook inside")
        return jsonify(
            {
                "message": "Notebook executed successfully",
                "output_notebook": output_path,
            }
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 500
