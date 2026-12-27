## Exercise 23 - Strings, Bytes, and Character Encodings


# Terminal: python ex23_strings_bytes_and_character_encodings.py utf-8 strict
# The book requires languages.txt in the current working directory.

# sys.argv supplies the requested encoding and error handling mode.
import sys
script, input_encoding, error = sys.argv


# This function reads one line from the open language file.
def main(language_file, encoding, errors):
    line = language_file.readline()

    # An empty string means the file has reached its end.
    if line:
        # Convert and print the current line before reading another.
        print_line(line, encoding, errors)
        # The function calls itself again. This is recursion.
        return main(language_file, encoding, errors)


# Keep the encoding/decoding work in a separate function.
def print_line(line, encoding, errors):
    # strip() removes whitespace from both ends, including the newline.
    next_lang = line.strip()
    # encode() converts a string to a bytes object using the chosen encoding.
    raw_bytes = next_lang.encode(encoding, errors=errors)
    # decode() converts the bytes back into text using the same encoding.
    cooked_string = raw_bytes.decode(encoding, errors=errors)

    # Print both forms so I can compare the bytes with the decoded string.
    print(raw_bytes, "<===>", cooked_string)


# Read the language names from a UTF-8 text file.
languages = open("languages.txt", encoding="utf-8")

# Start the process using the arguments supplied at the terminal.
main(languages, input_encoding, error)
