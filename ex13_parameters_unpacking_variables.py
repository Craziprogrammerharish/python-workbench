## Exercise 13 - Parameters, Unpacking, Variables

# Import command-line arguments from the sys module.
from sys import argv

# Unpack the script name and three arguments into variables.
script, first, second, third = argv

# Display each variable.
print("The script is called:", script)
print("Your first variable is:", first)
print("Your second variable is:", second)
print("Your third variable is:", third)