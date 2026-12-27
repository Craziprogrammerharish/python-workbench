## Exercise 16 - Reading and Writing Files


# Terminal: python ex16_reading_and_writing_files.py practice_output.txt
# Use a disposable practice destination. Write mode can erase its existing contents.

from sys import argv

# Take the target filename from the terminal arguments.
script, filename = argv

# Warn the user before changing the file.
print(f"We're going to erase {filename}.")
print("If you don't want that, hit CTRL-C (^C).")
print("If you do want that, hit RETURN.")

# Wait for confirmation; Ctrl+C stops the script before opening the file.
input("?")

# Opening with 'w' clears an existing file or creates a new one.
print("Opening the file...")
target = open(filename, 'w')

print("Truncating the file.  Goodbye!")
# truncate() empties the file again. It is redundant after opening in 'w' here.
target.truncate()

print("Now I'm going to ask you for three lines.")

# Collect three separate lines as strings.
line1 = input("line 1: ")
line2 = input("line 2: ")
line3 = input("line 3: ")

print("I'm going to write these to the file.")

# write() does not insert a newline automatically, so add one after each line.
target.write(line1)
target.write("\n")
target.write(line2)
target.write("\n")
target.write(line3)
target.write("\n")

print("And finally, we close it.")
# Close the file to release it and flush buffered writes.
target.close()
