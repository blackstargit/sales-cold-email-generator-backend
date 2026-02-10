from .increment_alphabet import increment_alphabet


def check_column_and_continue(worksheet, column_letter):

    col_values = worksheet.col_values(column_letter)
    print(col_values)
    # Start iterating from the first cell in the column
    for i, value in enumerate(col_values):
        if value == "":
            print(f"Found an empty cell at {column_letter}{i+1}")
            # Break or return if you want to stop when an empty cell is found
            break
        else:
            print(f"Cell {column_letter}{i+1} is not empty, moving to the next one.")
            print("type", type(column_letter))
            if(isinstance(column_letter, str)):
                column_letter = chr(64 + int(column_letter))
            column_letter = increment_alphabet(column_letter, 1)

    return column_letter
