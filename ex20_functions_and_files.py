## Exercise 20 - Functions and Files


# Terminal: python ex20_functions_and_files.py sample.txt

from sys import argv

# Get the path to the input file from the terminal.
script, input_file = argv

# read() reads all remaining text from the current file position.
def print_all(f):
    print(f.read())

# seek(0) moves the file pointer back to the start.
def rewind(f):
    f.seek(0)

# readline() reads one line and advances the file pointer.
def print_a_line(line_count, f):
    print(line_count, f.readline())

# Open the file once and pass the same file object to each function.
current_file = open(input_file)

print("First let's print the whole file:\n")

# Print the whole file first, which moves the file pointer to the end.
print_all(current_file)

print("Now let's rewind, kind of like a tape.")

# Move the file pointer back so the next read starts at line one.
rewind(current_file)

print("Let's print three lines:")

# Keep track of the line number separately from the file position.
current_line = 1
print_a_line(current_line, current_file)

# Increase the counter and read the next line.
current_line = current_line + 1
print_a_line(current_line, current_file)

# Increase the counter again and read the third line.
current_line = current_line + 1
print_a_line(current_line, current_file)
