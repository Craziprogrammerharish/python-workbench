# ==================================================
# 01. PYTHON SYNTAX AND COMMENTS
# ==================================================

# This is a single-line comment.

print("Hello, Python!")
print("Learning Python Foundations")


# ==================================================
# 02. VARIABLES AND CONSTANTS
# ==================================================

name = "Harish"
age = 28
role = "AI Engineer"

PI = 3.14159

print(name)
print(age)
print(role)
print(PI)


# ==================================================
# 03. DATA TYPES
# ==================================================

# Integer
number = 100

# Float
price = 99.50

# String
language = "Python"

# Boolean
is_learning = True

# None
result = None

print(type(number))
print(type(price))
print(type(language))
print(type(is_learning))
print(type(result))


# ==================================================
# 04. TYPE CONVERSION
# ==================================================

a = "100"
b = 25

print(int(a))
print(float(a))
print(str(b))
print(bool(b))


# ==================================================
# 05. ARITHMETIC OPERATORS
# ==================================================

a = 20
b = 6

print(a + b)   # Addition
print(a - b)   # Subtraction
print(a * b)   # Multiplication
print(a / b)   # Division
print(a // b)  # Floor division
print(a % b)   # Modulus
print(a ** b)  # Exponentiation


# ==================================================
# 06. COMPARISON OPERATORS
# ==================================================

a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# ==================================================
# 07. LOGICAL OPERATORS
# ==================================================

a = True
b = False

print(a and b)
print(a or b)
print(not a)


# ==================================================
# 08. ASSIGNMENT OPERATORS
# ==================================================

x = 10

x += 5
print(x)

x -= 3
print(x)

x *= 2
print(x)

x /= 4
print(x)


# ==================================================
# 09. MEMBERSHIP AND IDENTITY OPERATORS
# ==================================================

numbers = [10, 20, 30]

print(20 in numbers)
print(50 not in numbers)

a = [1, 2]
b = [1, 2]
c = a

print(a == b)  # Same values
print(a is b)  # Different objects
print(a is c)  # Same object


# ==================================================
# 10. INPUT AND OUTPUT
# ==================================================

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Name:", name)
print("Age:", age)

# Formatted string
print(f"My name is {name} and I am {age} years old.")


# ==================================================
# 11. STRINGS
# ==================================================

text = "Python Programming"

print(text)
print(len(text))
print(text.upper())
print(text.lower())
print(text.replace("Python", "AI"))
print(text.split())

# Indexing
print(text[0])
print(text[-1])

# Slicing
print(text[0:6])
print(text[:6])
print(text[7:])
print(text[::-1])


# ==================================================
# 12. LIST
# ==================================================

skills = ["Python", "SQL", "RAG"]

skills.append("MCP")
skills.insert(1, "Machine Learning")
skills.remove("SQL")

print(skills)
print(skills[0])
print(len(skills))

skills.sort()
print(skills)


# ==================================================
# 13. TUPLE
# ==================================================

coordinates = (10, 20, 30)

print(coordinates)
print(coordinates[0])
print(len(coordinates))

# Tuple unpacking
x, y, z = coordinates

print(x, y, z)


# ==================================================
# 14. SET
# ==================================================

numbers = {10, 20, 20, 30}

numbers.add(40)
numbers.discard(10)

print(numbers)

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # Union
print(a & b)  # Intersection
print(a - b)  # Difference


# ==================================================
# 15. DICTIONARY
# ==================================================

employee = {
    "name": "Harish",
    "role": "AI Engineer",
    "experience": 3
}

print(employee["name"])
print(employee.get("role"))

employee["location"] = "Bengaluru"
employee["experience"] = 4

print(employee.keys())
print(employee.values())
print(employee.items())
print(employee)


# ==================================================
# 16. CONDITIONAL STATEMENTS
# ==================================================

marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 50:
    print("Grade B")
else:
    print("Fail")


# ==================================================
# 17. FOR LOOP
# ==================================================

for number in range(1, 6):
    print(number)

skills = ["Python", "SQL", "AI"]

for skill in skills:
    print(skill)


# ==================================================
# 18. WHILE LOOP
# ==================================================

count = 1

while count <= 5:
    print(count)
    count += 1


# ==================================================
# 19. BREAK, CONTINUE AND PASS
# ==================================================

for number in range(1, 10):
    if number == 5:
        break
    print(number)

for number in range(1, 6):
    if number == 3:
        continue
    print(number)

if True:
    pass


# ==================================================
# 20. NESTED LOOPS
# ==================================================

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# ==================================================
# 21. FUNCTIONS
# ==================================================

def greet():
    print("Hello, Python!")


greet()


# Function with parameters

def add(a, b):
    return a + b


result = add(10, 20)
print(result)


# Default argument

def greet_user(name="Developer"):
    return f"Hello, {name}"


print(greet_user())
print(greet_user("Harish"))


# Keyword arguments

def employee_details(name, role):
    print(name, role)


employee_details(role="AI Engineer", name="Harish")


# ==================================================
# END OF DAY 01 - PYTHON FOUNDATIONS
# ==================================================