## Exercise 15 - Reading Files


# Terminal: python ex15_reading_files.py sample.txt

# Read the filename from the command-line arguments.
from sys import argv

script, filename = argv

# open() creates a file object. The default mode is read mode.
txt = open(filename)

print(f"Here's your file {filename}:")
# .read() gets the full text from the file.
print(txt.read())

# Ask for another filename instead of using argv this time.
print("Type the filename again:")
file_again = input("> ")

# Open the file name entered at the prompt.
txt_again = open(file_again)

# Read and display the contents of that file.
print(txt_again.read())
