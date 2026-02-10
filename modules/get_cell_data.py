import nbformat
import re

def get_cell_data(notebook_path, cell_index):
    try:
        # Load the notebook
        with open(notebook_path, 'r', encoding='utf-8') as notebook_file:
            notebook_content = nbformat.read(notebook_file, as_version=4)
        
        # Get the cell data
        cells = notebook_content['cells']
        if 0 <= cell_index < len(cells):
            cell = cells[cell_index]
            if cell['cell_type'] == 'code':
                # Extract outputs
                outputs = cell.get('outputs', [])
                # Convert outputs to a more readable format
                output_texts = []
                for output in outputs:
                    if 'text' in output:
                        output_texts.append(output['text'])
                    elif 'data' in output and 'text/plain' in output['data']:
                        output_texts.append(output['data']['text/plain'])
                    elif 'data' in output and 'text/html' in output['data']:
                        output_texts.append(output['data']['text/html'])
                combined_output = '\n'.join(output_texts)
                
                # Extract the desired part using regex
                pattern = r"1\..*?5\..*"
                matches = re.search(pattern, combined_output, re.DOTALL)
                
                if matches:
                    return matches.group(0)
                else:
                    return combined_output
            else:
                return ["The cell is not of type 'code'."]
        else:
            return ["Cell index out of range."]
    
    except FileNotFoundError:
        return ["Notebook file not found."]
    except Exception as e:
        return [f"An error occurred: {str(e)}"]



