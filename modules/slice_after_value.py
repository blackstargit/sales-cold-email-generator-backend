def split_by_delimiter(lst, delimiter):
    result = []
    current_chunk = []

    for item in lst:
        if item == delimiter:
            if current_chunk:
                result.append(current_chunk)
                current_chunk = []
        else:
            current_chunk.append(item)

    if current_chunk:  # Append the last chunk if it exists
        result.append(current_chunk)

    return result


def slice_after_value(data, identifier):
    delimiter = "------------------------------------------------------------"
    result = split_by_delimiter(data, delimiter)
    filtered = [[item for item in sublist if item] for sublist in result]
    filtered_data = [sublist for sublist in filtered if sublist]
    cleaned_parts = []
    cleaned_data = []
    cleaned_value = []
    # print("filtered_data", filtered_data)

    for sublist in filtered_data:
        cleaned_sublist = []

        for value in sublist:
            value = value.strip()
            # print("value  ", value)
            print("value", value)

            for idx in range(10):
                value = value.replace(str(idx), "")
                value = value.replace(str(idx) + ".", "")

            # Remove other unwanted characters
            value = value.replace("-", "")
            value = value.replace("Ъ", "")
            value = value.replace("ъ", "")
            value = value.replace("—", "")
            value = value.replace("*", "")
            value = value.replace('"', "")
            value = value.replace(':', "")
            value = value.replace("•", "")
            value = value.replace("Џ", "")
            value = value.replace(")", "")
            value = value.replace("(", "")
            value = value.replace("N/A", "")
            value = value.replace("n/a", "")
            value = value.replace("Example:", "")
            value = value.replace(
                "Number of tokens", ""
            )
            value = value.replace( "exceeded maximum context length (512).", "")
            value = value.replace("Icebreaker", "")

            cleaned_value = value.strip()
            # print("CLEANED_VALUE", cleaned_value)

            if cleaned_value:
                # print("CLEANED_VALUE", cleaned_value)
                cleaned_sublist.append(cleaned_value)

        if cleaned_sublist:
            cleaned_parts.append(cleaned_sublist)

    # print("cleaned_parts: ", cleaned_parts)

    min_length = min(len(cleaned_parts), len(identifier))
    print("lengths:", min_length, len(cleaned_parts), len(identifier))
    
    for idx in range(min_length):
        sublist = cleaned_parts[idx]  # Get the current sublist
        id_value = identifier[idx]  # Get the corresponding id

        if sublist:
            # Append the cleaned parts along with the identifier to the result
            cleaned_data.append({"data": sublist, "id": id_value})

    for idx in range(min_length, len(identifier)):
        id_value = identifier[idx]
        # Append an empty list for extra identifiers, or handle as needed
        cleaned_data.append({"id": id_value, "data": []})

    for idx in range(min_length, len(cleaned_parts)):
        sublist = cleaned_parts[idx]  # Get the current sublist
        print("is this the one working")
        # Append an empty list for extra identifiers, or handle as needed
        cleaned_data.append({"id": [], "data": sublist})

    # print("cleaned_data", cleaned_data)

    return cleaned_data
