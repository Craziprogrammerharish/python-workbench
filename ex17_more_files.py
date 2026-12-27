## Exercise 17 - More Files


# Terminal: python ex17_more_files.py sample.txt practice_copy.txt
# Use a disposable practice destination. Write mode can erase its existing contents.

from sys import argv
# exists() checks whether the destination path already exists.
from os.path import exists

# Get the source and destination filenames from argv.
script, from_file, to_file = argv

print(f"Copying from {from_file} to {to_file}")

# we could do these two on one line, how?
# Open the source file and read its text into memory.
in_file = open(from_file)
indata = in_file.read()

# The book says bytes, but len() here actually counts string characters.
print(f"The input file is {len(indata)} bytes long")

# Check if the destination already exists and wait for confirmation.
print(f"Does the output file exist? {exists(to_file)}")
print("Ready, hit RETURN to continue, CTRL-C to abort.")
input()

# Open the destination in write mode, so existing content is replaced.
out_file = open(to_file, 'w')
# Write the source text into the destination file.
out_file.write(indata)

print("Alright, all done.")

# Close both files after the copy.
out_file.close()
in_file.close()
