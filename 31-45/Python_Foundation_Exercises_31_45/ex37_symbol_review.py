## Exercise 37 - Symbol Review
## Exercise 37 - Symbol Review

# Data types
a = 10
b = 3.5
name = "Harish"
status = True
numbers = [1, 2, 3, 4]
person = {"name": "Harish", "age": 28}

print(a, b, name, status, numbers, person)


# Arithmetic operators
print(a + 3)
print(a - 3)
print(a * 3)
print(a / 3)
print(a // 3)
print(a % 3)
print(a ** 3)


# Comparison operators
print(a == 10)
print(a != 10)
print(a > 5)
print(a < 5)
print(a >= 10)
print(a <= 10)


# Logical operators
print(True and False)
print(True or False)
print(not True)


# Assignment operators
x = 10
x += 5
x -= 2
x *= 2
x /= 2

print(x)


# Conditional statements
if a > 10:
    print("Greater")
elif a == 10:
    print("Equal")
else:
    print("Smaller")


# For loop
for number in numbers:
    print(number)


# While loop
i = 0

while i < 5:
    print(i)
    i += 1


# Break and continue
for i in range(10):
    if i == 3:
        continue
    if i == 7:
        break
    print(i)


# Membership operators
print(2 in numbers)
print(5 not in numbers)


# Identity operators
x = numbers
print(x is numbers)
print(x is not numbers)


# Functions
def add(a, b):
    return a + b

print(add(10, 20))


# Lambda function
square = lambda x: x ** 2

print(square(5))


# String formatting
print("Name: %s" % name)
print("Number: %d" % a)
print("Decimal: %.2f" % b)
print("Name: {}".format(name))
print(f"Name: {name}")


# Escape sequences
print("Python\nSQL")
print("Python\tSQL")
print("C:\\Users\\Harish")


# Exception handling
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Execution completed")


# Class and object
class Person:

    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, {self.name}")


user = Person("Harish")
user.greet()


# Generator
def generate_numbers():
    yield 1
    yield 2
    yield 3


for number in generate_numbers():
    print(number)


# Import module
import math

print(math.sqrt(100))


# Context manager
with open("symbol_practice.txt", "w") as file:
    file.write("Python symbol revision")


# Assert
assert a == 10


# Delete dictionary item
del person["age"]

print(person)



# No standalone program in the book; review its symbol tables.
# Keywords: if, elif, else, for, while, def, return, class, import, try, except, yield.
# Data types, escape sequences, old-style % formatting and operators.
# Read existing code, trace variables and explain each function.
