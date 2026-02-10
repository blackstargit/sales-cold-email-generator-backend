def increment_alphabet(letter, times):
    # Ensure the letter is in the alphabet

    if letter.isalpha() and len(letter) == 1:
        # Convert letter to its ASCII value
        current_value = ord(letter)
        
        # Increment the letter's ASCII value
        new_value = current_value + times
        
        # Ensure it wraps around if it goes past 'z' or 'Z'
        if letter.islower():
            new_value = new_value if new_value <= ord('z') else ord('a') + (new_value - ord('z') - 1)
        else:
            new_value = new_value if new_value <= ord('Z') else ord('A') + (new_value - ord('Z') - 1)
        
        # Convert back to a letter
        new_letter = chr(new_value)
        return new_letter
    else:
        raise ValueError("Input must be a single alphabetic character.")