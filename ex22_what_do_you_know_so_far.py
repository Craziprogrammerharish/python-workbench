## Exercise 22 - What Do You Know So Far?


# 1. Variables and data types
name = "Harish"
age = 28
height = 178.5
is_engineer = True

print(name, age, height, is_engineer)

# 2. Arithmetic operators
a = 20
b = 5

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)

# 3. Comparison operators
print(a > b)
print(a < b)
print(a == b)
print(a != b)

# 4. String formatting
print(f"My name is {name} and I am {age} years old.")
print("My name is {}".format(name))

# 5. String operations
print("Python" + " Programming")
print("Python " * 3)

# 6. Escape sequences
print("Python\nSQL\nMachine Learning")
print("Name:\tHarish")

# 7. User input
skill = input("Enter your favourite skill: ")
print(f"My favourite skill is {skill}")

# 8. Variable unpacking
x, y, z = 10, 20, 30
print(x, y, z)

# 9. Functions and parameters
def greet(name):
    print(f"Hello, {name}")

greet(name)

# 10. Functions with return values
def add(a, b):
    return a + b

result = add(10, 20)
print(result)

# 11. Returning multiple values
def calculate(a, b):
    return a + b, a - b, a * b

addition, subtraction, multiplication = calculate(20, 5)

print(addition, subtraction, multiplication)

# 12. File writing
file = open("revision_practice.txt", "w")
file.write("Learning Python Fundamentals\n")
file.write("Practicing every day\n")
file.close()

# 13. File reading
file = open("revision_practice.txt", "r")
print(file.read())

# Move the file pointer back to the beginning.
file.seek(0)

# Read the first line.
print(file.readline())
file.close()

# This exercise has no Python program in the book.
# Review exercises 1 to 21 and write down the symbols and keywords used.
# For each symbol, learn its name, meaning and where it is used.
# Examples to revise: print, input, =, +, -, *, /, %, <, >, ==, #, quotes,
# parentheses, f-strings, import, argv, def, return, open, read and write.
# Recall the list without looking, then check anything that is missing.
