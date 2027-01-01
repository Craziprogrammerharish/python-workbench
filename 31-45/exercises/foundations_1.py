# ==============================================================
## PYTHON FOUNDATIONS - MASTER WORKBENCH
# ==============================================================
# Learning method:
# Understand -> Code -> Execute -> Observe -> Recall -> Explain
#
# Scope:
# 01. Syntax and comments
# 02. Variables and constants
# 03. All built-in data types
# 04. Type conversion
# 05. All major operators
# 06. Input and output
# 07. Strings
# 08. Lists
# 09. Tuples
# 10. Sets
# 11. Dictionaries
# 12. Data structure differences
# 13. Conditional statements
# 14. For loops
# 15. While loops
# 16. Nested loops
# 17. Loops with conditional statements
# 18. Loop control statements
# 19. Comprehensions
# 20. Functions
# 21. Function arguments
# 22. Variable scope
# 23. Recursion
# 24. Lambda functions
# 25. Map, Filter and Reduce
# ==============================================================


# ==============================================================
## 01. SYNTAX, COMMENTS AND INDENTATION
# ==============================================================

print("\n========== 01. SYNTAX ==========")

# FIRST PRINCIPLE:
# Programming means giving instructions to a computer.
# Syntax defines how those instructions must be written.
# Python uses indentation to identify blocks of code.

# RULES:
# 1. Python is case-sensitive.
# 2. Use four spaces for indentation by convention.
# 3. Statements generally end with a newline.
# 4. Comments begin with #.
# 5. Triple-quoted strings are not actual comments.

# Example 1: Basic statement
print("Hello, Python!")

# Example 2: Comments
# This line will not execute.
print("This line will execute.")

# Example 3: Indentation
if True:
    print("Inside the block")

print("Outside the block")

# Example 4: Case sensitivity
name = "Harish"
Name = "Python"

print("name:", name)
print("Name:", Name)

# KEY POINT:
# name and Name are different identifiers.


# ==============================================================
## 02. VARIABLES AND CONSTANTS
# ==============================================================

print("\n========== 02. VARIABLES ==========")

# FIRST PRINCIPLE:
# A variable is a name bound to an object.
# Assignment creates or changes that binding.

# SYNTAX:
# variable_name = value

# RULES:
# 1. Names can contain letters, digits and underscores.
# 2. Names cannot begin with a digit.
# 3. Reserved keywords cannot be variable names.
# 4. Names are case-sensitive.
# 5. Prefer meaningful snake_case names.

# Example 1: Basic assignment
employee_name = "Harish"
employee_age = 28
monthly_salary = 50000

print("Name:", employee_name)
print("Age:", employee_age)
print("Salary:", monthly_salary)

# Example 2: Multiple assignment
a, b, c = 10, 20, 30
print("Multiple assignment:", a, b, c)

# Example 3: Same object assignment
x = y = z = 100
print("Same value:", x, y, z)

# Example 4: Dynamic typing
value = 100
print("Before:", value, type(value).__name__)

value = "Python"
print("After:", value, type(value).__name__)

# Example 5: Swapping and constants
a = 10
b = 20

a, b = b, a

print("After swapping:", a, b)

PI = 3.14159
MAX_RETRIES = 3

print("Constant PI:", PI)

# KEY POINTS:
# Python is dynamically typed.
# Objects have types; names can be rebound.
# Uppercase constants are a convention, not enforced.


# ==============================================================
## 03. ALL BUILT-IN DATA TYPES
# ==============================================================

print("\n========== 03. DATA TYPES ==========")

# FIRST PRINCIPLE:
# A data type determines:
# - What kind of value an object represents.
# - What operations can be performed on it.
# - How the object behaves.

# COMMON BUILT-IN DATA TYPE CLASSIFICATION:
#
# Numeric:
# int, float, complex
#
# Boolean:
# bool
#
# Text:
# str
#
# Sequence:
# list, tuple, range
#
# Mapping:
# dict
#
# Set:
# set, frozenset
#
# Binary:
# bytes, bytearray, memoryview
#
# Null:
# NoneType


# --------------------------------------------------------------
## 03.1 INTEGER - int
# --------------------------------------------------------------

# Whole numbers without decimal points.
# Python integers support arbitrary precision,
# limited by available memory.

a = 100
b = -50
c = 0

print("Integer:", a, type(a).__name__)
print("Negative integer:", b)
print("Zero:", c)
print("Integer calculation:", a + b)


# --------------------------------------------------------------
## 03.2 FLOAT - float
# --------------------------------------------------------------

# Represents floating-point numbers.
# Floats have limited precision.

a = 10.5
b = -2.75
c = 1.5e3

print("Float:", a, type(a).__name__)
print("Negative float:", b)
print("Scientific notation:", c)
print("Float calculation:", a + b)

# Floating-point precision example
print("0.1 + 0.2:", 0.1 + 0.2)

# KEY POINT:
# Floating-point representation is approximate.
# Use Decimal when exact decimal arithmetic is needed.


# --------------------------------------------------------------
## 03.3 COMPLEX - complex
# --------------------------------------------------------------

# Contains real and imaginary components.
# Python uses j for the imaginary unit.

a = 3 + 4j
b = 2 - 1j

print("Complex number:", a)
print("Real part:", a.real)
print("Imaginary part:", a.imag)
print("Complex addition:", a + b)


# --------------------------------------------------------------
## 03.4 BOOLEAN - bool
# --------------------------------------------------------------

# Represents logical truth values:
# True or False.

is_active = True
is_deleted = False

print("Active:", is_active)
print("Deleted:", is_deleted)
print("10 > 5:", 10 > 5)
print("Boolean type:", type(is_active).__name__)

# bool is a subclass of int.
print("True + True:", True + True)


# --------------------------------------------------------------
## 03.5 STRING - str
# --------------------------------------------------------------

# An immutable sequence of Unicode characters.

name = "Harish"
language = 'Python'
message = """Learning Python
from first principles."""

print("Name:", name)
print("Language:", language)
print("Multiline string:", message)
print("String type:", type(name).__name__)


# --------------------------------------------------------------
## 03.6 LIST - list
# --------------------------------------------------------------

# Ordered, mutable collection.
# Allows duplicates and mixed data types.

numbers = [10, 20, 30, 20]
mixed = [100, "Python", True, 3.14]

print("List:", numbers)
print("Mixed list:", mixed)

numbers.append(40)
print("Updated list:", numbers)


# --------------------------------------------------------------
## 03.7 TUPLE - tuple
# --------------------------------------------------------------

# Ordered, immutable sequence.
# Allows duplicates.

coordinates = (10, 20, 30)
single_item = (100,)

print("Tuple:", coordinates)
print("Single-item tuple:", single_item)
print("First element:", coordinates[0])

# A comma creates a one-element tuple.
print("Type of (100):", type((100)).__name__)
print("Type of (100,):", type((100,)).__name__)


# --------------------------------------------------------------
## 03.8 RANGE - range
# --------------------------------------------------------------

# Immutable sequence of integers.
# Generates values without storing every integer individually.

a = range(5)
b = range(1, 6)
c = range(2, 11, 2)

print("Range:", a)
print("Range values:", list(a))
print("Start and stop:", list(b))
print("With step:", list(c))


# --------------------------------------------------------------
## 03.9 SET - set
# --------------------------------------------------------------

# Mutable collection of unique, hashable elements.
# Does not support positional indexing.

numbers = {10, 20, 20, 30}

print("Unique values:", numbers)

numbers.add(40)
print("Updated set:", numbers)

# Set display order is not guaranteed.


# --------------------------------------------------------------
## 03.10 FROZENSET - frozenset
# --------------------------------------------------------------

# Immutable version of a set.

numbers = frozenset([10, 20, 20, 30])

print("Frozen set:", numbers)
print("Membership:", 20 in numbers)
print("Type:", type(numbers).__name__)

# Cannot add or remove elements.


# --------------------------------------------------------------
## 03.11 DICTIONARY - dict
# --------------------------------------------------------------

# Mutable mapping of unique keys to values.
# Keys must be hashable.
# Dictionaries preserve insertion order.

employee = {
    "name": "Harish",
    "role": "AI Engineer",
    "experience": 3
}

print("Dictionary:", employee)
print("Name:", employee["name"])
print("Role:", employee["role"])


# --------------------------------------------------------------
## 03.12 BYTES - bytes
# --------------------------------------------------------------

# Immutable sequence of integers from 0 to 255.
# Commonly used for binary data, files and network communication.

data = b"Python"

print("Bytes:", data)
print("First byte:", data[0])
print("Decoded:", data.decode("utf-8"))


# --------------------------------------------------------------
## 03.13 BYTEARRAY - bytearray
# --------------------------------------------------------------

# Mutable sequence of bytes.

data = bytearray(b"Python")

print("Before:", data)

data[0] = 74

print("After:", data)
print("Decoded:", data.decode("utf-8"))


# --------------------------------------------------------------
## 03.14 MEMORYVIEW - memoryview
# --------------------------------------------------------------

# Provides access to buffer data without copying it.
# Useful for efficient binary data processing.

data = bytearray(b"ABC")
view = memoryview(data)

print("Memory view values:", view.tolist())

view[0] = 90

print("Modified original data:", data)


# --------------------------------------------------------------
## 03.15 NONE - NoneType
# --------------------------------------------------------------

# Represents the absence of a value.
# None is not the same as zero, False or an empty string.

result = None

print("Value:", result)
print("Type:", type(result).__name__)
print("Is None:", result is None)
print("None equals zero:", result == 0)


# --------------------------------------------------------------
## 03.16 TYPE CHECKING
# --------------------------------------------------------------

value = 100

print("Exact type:", type(value))
print("Is integer:", isinstance(value, int))
print("Is string:", isinstance(value, str))
print("Is int or float:", isinstance(value, (int, float)))

# DIFFERENCE:
# type() returns the exact type.
# isinstance() also considers inheritance.

print("Exact bool type:", type(True) is bool)
print("Boolean is an int subclass:", isinstance(True, int))


# ==============================================================
## 04. TYPE CONVERSION - TYPE CASTING
# ==============================================================

print("\n========== 04. TYPE CONVERSION ==========")

# FIRST PRINCIPLE:
# Type conversion transforms a value into another representation.
#
# Two categories:
# 1. Implicit conversion - performed automatically by Python.
# 2. Explicit conversion - requested by the programmer.
#
# Not every type can be converted to every other type.


# --------------------------------------------------------------
## 04.1 IMPLICIT CONVERSION
# --------------------------------------------------------------

a = 10
b = 2.5

result = a + b

print("Implicit conversion:", result)
print("Result type:", type(result).__name__)

# Integer participates in floating-point arithmetic.


# --------------------------------------------------------------
## 04.2 INTEGER CONVERSION
# --------------------------------------------------------------

print("String to int:", int("100"))
print("Float to int:", int(10.99))
print("Negative float to int:", int(-10.99))
print("Boolean to int:", int(True))
print("Binary string to int:", int("1010", 2))

# int() truncates floats towards zero.
# int("10.5") raises ValueError.


# --------------------------------------------------------------
## 04.3 FLOAT CONVERSION
# --------------------------------------------------------------

print("Integer to float:", float(100))
print("String to float:", float("25.75"))
print("Boolean to float:", float(True))
print("Scientific notation:", float("1.5e3"))


# --------------------------------------------------------------
## 04.4 COMPLEX CONVERSION
# --------------------------------------------------------------

print("Integer to complex:", complex(10))
print("Real and imaginary:", complex(3, 4))
print("String to complex:", complex("2+3j"))


# --------------------------------------------------------------
## 04.5 STRING CONVERSION
# --------------------------------------------------------------

print("Integer to string:", str(100))
print("Float to string:", str(10.5))
print("Boolean to string:", str(True))
print("List to string:", str([1, 2, 3]))
print("None to string:", str(None))

# str(list) creates a textual representation.
# It does not join the individual elements.


# --------------------------------------------------------------
## 04.6 BOOLEAN CONVERSION
# --------------------------------------------------------------

print("bool(0):", bool(0))
print("bool(1):", bool(1))
print("bool(-10):", bool(-10))
print("bool(''):", bool(""))
print("bool('False'):", bool("False"))
print("bool([]):", bool([]))
print("bool([0]):", bool([0]))
print("bool(None):", bool(None))

# FALSY VALUES:
# False, None, numeric zero and empty containers.
#
# Non-empty strings are truthy.
# Therefore bool("False") returns True.


# --------------------------------------------------------------
## 04.7 LIST CONVERSION
# --------------------------------------------------------------

print("Tuple to list:", list((1, 2, 3)))
print("String to list:", list("Python"))
print("Set to list:", list({1, 2, 3}))
print("Range to list:", list(range(5)))
print("Dictionary to list:", list({"a": 1, "b": 2}))

# Converting a dictionary to a list returns its keys.


# --------------------------------------------------------------
## 04.8 TUPLE CONVERSION
# --------------------------------------------------------------

print("List to tuple:", tuple([1, 2, 3]))
print("String to tuple:", tuple("AI"))
print("Range to tuple:", tuple(range(5)))


# --------------------------------------------------------------
## 04.9 SET AND FROZENSET CONVERSION
# --------------------------------------------------------------

print("List to set:", set([1, 1, 2, 3]))
print("String to set:", set("banana"))
print("Tuple to set:", set((10, 20, 30)))
print("List to frozenset:", frozenset([1, 2, 2, 3]))

# Set conversion removes duplicates.
# Original ordering is not guaranteed.


# --------------------------------------------------------------
## 04.10 DICTIONARY CONVERSION
# --------------------------------------------------------------

pairs = [("name", "Harish"), ("role", "AI Engineer")]

print("Pairs to dictionary:", dict(pairs))

keys = ["name", "age"]
values = ["Harish", 28]

print("Using zip:", dict(zip(keys, values)))

employee = {"name": "Harish", "age": 28}

print("Dictionary keys:", list(employee.keys()))
print("Dictionary values:", list(employee.values()))
print("Dictionary pairs:", list(employee.items()))

# dict() can accept an iterable of key-value pairs.
# Each pair must contain exactly two elements.


# --------------------------------------------------------------
## 04.11 BINARY AND CHARACTER CONVERSION
# --------------------------------------------------------------

text = "Python"

encoded = text.encode("utf-8")

print("String to bytes:", encoded)
print("Bytes to string:", encoded.decode("utf-8"))
print("Bytes to bytearray:", bytearray(encoded))
print("Integers to bytes:", bytes([65, 66, 67]))
print("Character to Unicode code point:", ord("A"))
print("Code point to character:", chr(65))


# --------------------------------------------------------------
## 04.12 NUMBER SYSTEM CONVERSION
# --------------------------------------------------------------

number = 25

print("Decimal:", number)
print("Binary:", bin(number))
print("Octal:", oct(number))
print("Hexadecimal:", hex(number))

print("Binary to decimal:", int("11001", 2))
print("Octal to decimal:", int("31", 8))
print("Hex to decimal:", int("19", 16))


# --------------------------------------------------------------
## 04.13 INVALID CONVERSIONS
# --------------------------------------------------------------

# These examples use try-except to prevent execution from stopping.

try:
    int("Python")
except ValueError as error:
    print("Invalid integer conversion:", error)

try:
    int(None)
except TypeError as error:
    print("Invalid None conversion:", error)

# KEY POINTS:
# ValueError: acceptable type but unsuitable value.
# TypeError: unsupported type or operation.
# Conversion may lose information.
# Example: int(10.99) returns 10.


# ==============================================================
## 05. PYTHON OPERATORS
# ==============================================================

print("\n========== 05. OPERATORS ==========")

# FIRST PRINCIPLE:
# An operator performs an operation on one or more operands.
#
# Example:
# 10 + 20
# 10 and 20 are operands.
# + is the operator.
#
# Main categories:
# 1. Arithmetic
# 2. Comparison
# 3. Logical
# 4. Assignment
# 5. Bitwise
# 6. Membership
# 7. Identity


# --------------------------------------------------------------
## 05.1 ARITHMETIC OPERATORS
# --------------------------------------------------------------

a = 20
b = 6

print("Addition (+):", a + b)
print("Subtraction (-):", a - b)
print("Multiplication (*):", a * b)
print("True division (/):", a / b)
print("Floor division (//):", a // b)
print("Modulus (%):", a % b)
print("Exponentiation (**):", a ** b)

# / returns true division.
# // rounds the quotient down towards negative infinity.
# % returns the remainder consistent with floor division.
# ** calculates powers.

print("Negative floor division:", -7 // 3)
print("Negative modulus:", -7 % 3)
print("Square:", 5 ** 2)
print("Square root:", 25 ** 0.5)

# Unary arithmetic operators
number = 10

print("Unary plus:", +number)
print("Unary minus:", -number)

# Matrix multiplication operator: @
# Used by types that implement matrix multiplication,
# such as NumPy arrays.
# Built-in integers and lists do not support @ directly.


# --------------------------------------------------------------
## 05.2 COMPARISON OPERATORS
# --------------------------------------------------------------

# Compare values and generally return Boolean results.

a = 10
b = 20

print("Equal (==):", a == b)
print("Not equal (!=):", a != b)
print("Greater than (>):", a > b)
print("Less than (<):", a < b)
print("Greater or equal (>=):", a >= b)
print("Less or equal (<=):", a <= b)

# Chained comparison
age = 28

print("Chained comparison:", 18 <= age <= 60)

# String comparison is lexicographical.
print("String comparison:", "apple" < "banana")

# KEY POINT:
# = performs assignment.
# == compares values.


# --------------------------------------------------------------
## 05.3 LOGICAL OPERATORS
# --------------------------------------------------------------

# and: returns the first falsy operand or the last operand.
# or: returns the first truthy operand or the last operand.
# not: reverses truthiness and returns a Boolean.

print("True and True:", True and True)
print("True and False:", True and False)
print("False and True:", False and True)
print("False and False:", False and False)

print("True or True:", True or True)
print("True or False:", True or False)
print("False or True:", False or True)
print("False or False:", False or False)

print("not True:", not True)
print("not False:", not False)

# Example: Real-world condition
experience = 3
python_skill = True

eligible = experience >= 2 and python_skill

print("Job eligibility:", eligible)

# Logical operators can return non-Boolean operands.
print("10 and 20:", 10 and 20)
print("0 or 100:", 0 or 100)
print("Empty string fallback:", "" or "Default")

# SHORT-CIRCUIT EVALUATION:
# and stops when it finds a falsy operand.
# or stops when it finds a truthy operand.

print("Safe short circuit:", False and (10 / 0))


# --------------------------------------------------------------
## 05.4 ASSIGNMENT OPERATORS
# --------------------------------------------------------------

x = 10
print("Assignment (=):", x)

x = 10
x += 5
print("Addition assignment (+=):", x)

x = 10
x -= 5
print("Subtraction assignment (-=):", x)

x = 10
x *= 5
print("Multiplication assignment (*=):", x)

x = 10
x /= 5
print("Division assignment (/=):", x)

x = 10
x //= 3
print("Floor division assignment (//=):", x)

x = 10
x %= 3
print("Modulus assignment (%=):", x)

x = 10
x **= 2
print("Power assignment (**=):", x)

x = 10
x &= 6
print("Bitwise AND assignment (&=):", x)

x = 10
x |= 6
print("Bitwise OR assignment (|=):", x)

x = 10
x ^= 6
print("Bitwise XOR assignment (^=):", x)

x = 10
x <<= 1
print("Left shift assignment (<<=):", x)

x = 10
x >>= 1
print("Right shift assignment (>>=):", x)

# @= is matrix multiplication assignment.
# Requires a type that supports matrix multiplication.

# Assignment expression - walrus operator :=
# Assigns a value as part of an expression.

if (length := len("Python")) > 5:
    print("Walrus operator:", length)

# KEY POINT:
# Augmented assignment can mutate an object in place.
# Its behavior depends on the object's type.


# --------------------------------------------------------------
## 05.5 BITWISE OPERATORS
# --------------------------------------------------------------

# Operate on integer binary representations.
#
# a = 10 = 1010
# b =  6 = 0110

a = 10
b = 6

print("Binary a:", bin(a))
print("Binary b:", bin(b))

# AND: both bits must be 1.
print("Bitwise AND (&):", a & b)

# OR: at least one bit must be 1.
print("Bitwise OR (|):", a | b)

# XOR: bits must be different.
print("Bitwise XOR (^):", a ^ b)

# NOT: bitwise complement.
# For Python integers, ~x equals -x - 1.
print("Bitwise NOT (~):", ~a)

# Left shift: multiply by 2**n.
print("Left shift (<<):", a << 1)

# Right shift: floor divide by 2**n.
print("Right shift (>>):", a >> 1)

# Example: Check odd or even using bitwise AND.
number = 7

print("Is odd:", bool(number & 1))

# DIFFERENCE:
# Logical operators work with truthiness.
# Bitwise operators work on integer bits.


# --------------------------------------------------------------
## 05.6 MEMBERSHIP OPERATORS
# --------------------------------------------------------------

# in: checks whether an element exists.
# not in: checks whether an element does not exist.

numbers = [10, 20, 30]

print("20 in list:", 20 in numbers)
print("50 not in list:", 50 not in numbers)

text = "Python Programming"

print("Substring membership:", "Python" in text)

employee = {"name": "Harish", "age": 28}

print("Dictionary key membership:", "name" in employee)
print("Dictionary value membership:", "Harish" in employee.values())

# KEY POINT:
# Dictionary membership checks keys by default.


# --------------------------------------------------------------
## 05.7 IDENTITY OPERATORS
# --------------------------------------------------------------

# is: checks whether two references identify the same object.
# is not: checks whether they identify different objects.

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print("a == b:", a == b)
print("a is b:", a is b)
print("a is c:", a is c)
print("a is not b:", a is not b)

print("Object ID a:", id(a))
print("Object ID b:", id(b))
print("Object ID c:", id(c))

# INTERVIEW DIFFERENCE:
# == compares values.
# is compares object identity.

result = None

print("Recommended None check:", result is None)


# --------------------------------------------------------------
## 05.8 OPERATOR PRECEDENCE
# --------------------------------------------------------------

# Operator precedence determines evaluation grouping.
#
# Simplified order from high to low:
# 1. Parentheses and primary expressions
# 2. Exponentiation **
# 3. Unary +, -, ~
# 4. *, @, /, //, %
# 5. +, -
# 6. <<, >>
# 7. &
# 8. ^
# 9. |
# 10. Comparisons, membership and identity
# 11. not
# 12. and
# 13. or
# 14. Conditional expression
# 15. lambda
# 16. Assignment expression :=

print("10 + 5 * 2:", 10 + 5 * 2)
print("(10 + 5) * 2:", (10 + 5) * 2)
print("2 ** 3 ** 2:", 2 ** 3 ** 2)
print("-2 ** 2:", -2 ** 2)
print("(-2) ** 2:", (-2) ** 2)

# Most binary arithmetic operators associate left to right.
# Exponentiation associates right to left.
# Exponentiation binds less tightly than unary operators
# on its right-hand side.

print("2 ** -1:", 2 ** -1)

# BEST PRACTICE:
# Use parentheses when they improve readability.


# ==============================================================
## 06. INPUT AND OUTPUT
# ==============================================================

print("\n========== 06. INPUT AND OUTPUT ==========")

# FIRST PRINCIPLE:
# Input provides data to a program.
# Processing transforms the data.
# Output communicates the result.
#
# WORKFLOW:
# Input -> Process -> Output

# Example 1: print()
print("Python", "SQL", "AI")

# Example 2: Custom separator
print("Python", "SQL", "AI", sep=" | ")

# Example 3: Custom ending
print("Hello", end=" ")
print("World")

# Example 4: String formatting
name = "Harish"
salary = 50000

print("Using comma:", name, salary)
print("Using format:", "{} earns {}".format(name, salary))
print(f"Using f-string: {name} earns {salary:,}")

# Example 5: Numeric formatting
price = 1234.56789

print(f"Two decimal places: {price:.2f}")
print(f"Percentage: {0.85:.1%}")

# Interactive input examples:
# Uncomment these lines when practising manually.
# They are disabled to allow the entire cell to run continuously.

# name = input("Enter name: ")
# age = int(input("Enter age: "))
# print(f"Name: {name}, Age: {age}")

# KEY POINT:
# input() always returns a string.
# Convert it explicitly when numeric processing is required.


# ==============================================================
## 07. STRINGS - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 07. STRINGS ==========")

# FIRST PRINCIPLE:
# A string represents textual data.
# It is an ordered, immutable sequence of Unicode characters.
#
# Immutable means individual characters cannot be modified
# directly after creation.


# --------------------------------------------------------------
## 07.1 STRING CREATION
# --------------------------------------------------------------

a = "Python"
b = 'Programming'
c = """Artificial
Intelligence"""

print("Double quotes:", a)
print("Single quotes:", b)
print("Multiline:", c)


# --------------------------------------------------------------
## 07.2 INDEXING
# --------------------------------------------------------------

# Indexing accesses a single character.
# Positive indexing starts at 0.
# Negative indexing starts at -1 from the end.

text = "Python"

print("First character:", text[0])
print("Second character:", text[1])
print("Last character:", text[-1])
print("Second last:", text[-2])


# --------------------------------------------------------------
## 07.3 SLICING
# --------------------------------------------------------------

# SYNTAX:
# sequence[start:stop:step]
#
# start: inclusive.
# stop: exclusive.
# step: movement between positions.

text = "Python Programming"

print("First six characters:", text[0:6])
print("From beginning:", text[:6])
print("From index seven:", text[7:])
print("Every second character:", text[::2])
print("Reverse string:", text[::-1])


# --------------------------------------------------------------
## 07.4 STRING OPERATIONS
# --------------------------------------------------------------

a = "Python"
b = "AI"

print("Concatenation:", a + " " + b)
print("Repetition:", a * 3)
print("Length:", len(a))
print("Membership:", "Py" in a)
print("Equality:", a == "Python")


# --------------------------------------------------------------
## 07.5 CASE CONVERSION METHODS
# --------------------------------------------------------------

text = "python PROGRAMMING"

print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Title case:", text.title())
print("Capitalize:", text.capitalize())
print("Swap case:", text.swapcase())
print("Casefold:", text.casefold())


# --------------------------------------------------------------
## 07.6 CLEANING AND REPLACING
# --------------------------------------------------------------

text = "   Python Programming   "

print("Original:", repr(text))
print("Strip:", repr(text.strip()))
print("Left strip:", repr(text.lstrip()))
print("Right strip:", repr(text.rstrip()))
print("Replace:", text.replace("Python", "AI"))

# strip() removes characters from both ends.
# Without arguments, it removes whitespace.


# --------------------------------------------------------------
## 07.7 SPLIT AND JOIN
# --------------------------------------------------------------

text = "Python,SQL,RAG,MCP"

skills = text.split(",")

print("Split result:", skills)
print("Join result:", " | ".join(skills))

# split() converts a string into a list of substrings.
# join() combines strings using a separator.

words = "AI Engineering is powerful".split()

print("Words:", words)
print("Joined:", "-".join(words))


# --------------------------------------------------------------
## 07.8 SEARCH AND COUNT
# --------------------------------------------------------------

text = "banana"

print("Find:", text.find("a"))
print("Right find:", text.rfind("a"))
print("Index:", text.index("a"))
print("Count:", text.count("a"))
print("Missing find:", text.find("z"))

# DIFFERENCE:
# find() returns -1 when the substring is missing.
# index() raises ValueError.


# --------------------------------------------------------------
## 07.9 STRING VALIDATION
# --------------------------------------------------------------

print("Alphabetic:", "Python".isalpha())
print("Numeric digits:", "12345".isdigit())
print("Alphanumeric:", "Python123".isalnum())
print("Whitespace:", "   ".isspace())
print("Starts with:", "Python".startswith("Py"))
print("Ends with:", "Python".endswith("on"))
print("Lowercase:", "python".islower())
print("Uppercase:", "PYTHON".isupper())

# isdigit(), isdecimal() and isnumeric() differ for Unicode.
print("Decimal:", "123".isdecimal())
print("Superscript digit:", "²".isdigit())
print("Fraction numeric:", "½".isnumeric())


# --------------------------------------------------------------
## 07.10 ESCAPE CHARACTERS AND RAW STRINGS
# --------------------------------------------------------------

print("Newline:\nPython")
print("Tab:\tPython")
print("Quote: \"Python\"")
print("Backslash: \\")

path = r"C:\Users\Harish\Python"

print("Raw string:", path)

# Raw strings treat most backslashes literally.
# A raw string cannot end with an odd number of backslashes.


# --------------------------------------------------------------
## 07.11 STRING IMMUTABILITY
# --------------------------------------------------------------

text = "Python"

# Invalid:
# text[0] = "J"

new_text = "J" + text[1:]

print("Original string:", text)
print("New string:", new_text)

# String methods return new strings.
# They do not modify the original string.


# ==============================================================
## 08. LIST - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 08. LISTS ==========")

# FIRST PRINCIPLE:
# A list stores multiple objects in an ordered collection.
#
# PROPERTIES:
# - Ordered
# - Mutable
# - Allows duplicates
# - Supports indexing and slicing
# - Supports mixed data types
# - Dynamically resizable
#
# SYNTAX:
# variable = [element1, element2, element3]


# --------------------------------------------------------------
## 08.1 CREATION AND ACCESS
# --------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]
mixed = [10, "Python", True, 3.14]

print("Numbers:", numbers)
print("Mixed list:", mixed)
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Slicing:", numbers[1:4])


# --------------------------------------------------------------
## 08.2 ADDING ELEMENTS
# --------------------------------------------------------------

numbers = [10, 20]

numbers.append(30)
print("Append:", numbers)

numbers.extend([40, 50])
print("Extend:", numbers)

numbers.insert(1, 15)
print("Insert:", numbers)

# DIFFERENCE:
# append() adds one object.
# extend() adds each element from an iterable.
# insert() adds an object at a specific position.

a = [1, 2]
a.append([3, 4])

b = [1, 2]
b.extend([3, 4])

print("Append nested list:", a)
print("Extend list:", b)


# --------------------------------------------------------------
## 08.3 REMOVING ELEMENTS
# --------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

numbers.remove(20)
print("Remove by value:", numbers)

removed = numbers.pop()
print("Popped value:", removed)
print("After pop:", numbers)

del numbers[0]
print("Delete by index:", numbers)

numbers.clear()
print("After clear:", numbers)

# remove() deletes the first matching value.
# pop() removes and returns an element.
# del removes an indexed item or slice.
# clear() removes all elements.


# --------------------------------------------------------------
## 08.4 UPDATING AND SLICING
# --------------------------------------------------------------

numbers = [10, 20, 30, 40]

numbers[0] = 100
print("Updated index:", numbers)

numbers[1:3] = [200, 300]
print("Updated slice:", numbers)

print("Reverse slice:", numbers[::-1])


# --------------------------------------------------------------
## 08.5 SEARCHING AND AGGREGATION
# --------------------------------------------------------------

numbers = [10, 20, 30, 20, 40]

print("Length:", len(numbers))
print("Count:", numbers.count(20))
print("First matching index:", numbers.index(20))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))


# --------------------------------------------------------------
## 08.6 SORTING AND REVERSING
# --------------------------------------------------------------

numbers = [40, 10, 30, 20]

print("Original:", numbers)
print("sorted():", sorted(numbers))
print("Original unchanged:", numbers)

numbers.sort()
print("sort():", numbers)

numbers.sort(reverse=True)
print("Descending:", numbers)

numbers.reverse()
print("Reversed:", numbers)

# DIFFERENCE:
# sorted() returns a new list.
# list.sort() modifies the existing list and returns None.
# reverse() reverses current order, not necessarily sorted order.


# --------------------------------------------------------------
## 08.7 LIST COPYING AND REFERENCES
# --------------------------------------------------------------

original = [10, 20, 30]

alias = original
copied = original.copy()

alias.append(40)

print("Original:", original)
print("Alias:", alias)
print("Copied:", copied)

# Assignment does not copy the list.
# copy() creates a shallow copy.

nested = [[1, 2], [3, 4]]
shallow = nested.copy()

shallow[0].append(100)

print("Nested original:", nested)
print("Shallow copy:", shallow)

# Deep copy creates independent nested objects.

import copy

deep = copy.deepcopy(nested)
deep[0].append(200)

print("Original after deep copy modification:", nested)
print("Deep copy:", deep)


# --------------------------------------------------------------
## 08.8 NESTED LISTS
# --------------------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix:", matrix)
print("First row:", matrix[0])
print("Row 2, column 3:", matrix[1][2])

# Avoid shared nested references:
bad_matrix = [[0] * 3] * 3

bad_matrix[0][0] = 99

print("Shared rows:", bad_matrix)

good_matrix = [[0] * 3 for _ in range(3)]

good_matrix[0][0] = 99

print("Independent rows:", good_matrix)


# ==============================================================
## 09. TUPLE - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 09. TUPLES ==========")

# FIRST PRINCIPLE:
# A tuple stores an ordered sequence whose element references
# cannot be changed after creation.
#
# PROPERTIES:
# - Ordered
# - Immutable
# - Allows duplicates
# - Supports indexing and slicing
# - Can be hashable if all elements are hashable


# --------------------------------------------------------------
## 09.1 CREATION AND ACCESS
# --------------------------------------------------------------

numbers = (10, 20, 30, 20)
single = (100,)
empty = ()

print("Tuple:", numbers)
print("Single element:", single)
print("Empty tuple:", empty)
print("First element:", numbers[0])
print("Slicing:", numbers[1:3])


# --------------------------------------------------------------
## 09.2 TUPLE METHODS
# --------------------------------------------------------------

numbers = (10, 20, 30, 20)

print("Count:", numbers.count(20))
print("Index:", numbers.index(20))
print("Length:", len(numbers))
print("Sum:", sum(numbers))

# Tuples provide two main collection methods:
# count() and index().


# --------------------------------------------------------------
## 09.3 PACKING AND UNPACKING
# --------------------------------------------------------------

employee = "Harish", 28, "AI Engineer"

name, age, role = employee

print("Packed tuple:", employee)
print("Unpacked:", name, age, role)

first, *middle, last = (10, 20, 30, 40, 50)

print("First:", first)
print("Middle:", middle)
print("Last:", last)


# --------------------------------------------------------------
## 09.4 TUPLE OPERATIONS
# --------------------------------------------------------------

a = (1, 2)
b = (3, 4)

print("Concatenation:", a + b)
print("Repetition:", a * 3)
print("Membership:", 2 in a)

# Tuple concatenation creates a new tuple.


# --------------------------------------------------------------
## 09.5 TUPLE IMMUTABILITY
# --------------------------------------------------------------

coordinates = (10, 20)

# Invalid:
# coordinates[0] = 100

# Convert, modify and create a new tuple.
temporary = list(coordinates)
temporary[0] = 100
updated = tuple(temporary)

print("Original:", coordinates)
print("Updated:", updated)

# Important interview concept:
# A tuple may contain mutable objects.

data = ([1, 2], 100)

data[0].append(3)

print("Mutable list inside tuple:", data)

# The tuple still refers to the same list.
# The list itself can change.


# ==============================================================
## 10. SET - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 10. SETS ==========")

# FIRST PRINCIPLE:
# A set represents a collection of distinct, hashable elements.
#
# PROPERTIES:
# - No guaranteed positional order
# - Mutable
# - No duplicate elements
# - No positional indexing
# - Efficient average-case membership checking


# --------------------------------------------------------------
## 10.1 CREATION
# --------------------------------------------------------------

numbers = {10, 20, 20, 30}
empty_set = set()

print("Unique elements:", numbers)
print("Empty set:", empty_set)
print("Type of {}:", type({}).__name__)

# {} creates an empty dictionary.
# set() creates an empty set.


# --------------------------------------------------------------
## 10.2 ADDING AND REMOVING
# --------------------------------------------------------------

numbers = {10, 20, 30}

numbers.add(40)
print("Add:", numbers)

numbers.update([50, 60])
print("Update:", numbers)

numbers.remove(20)
print("Remove:", numbers)

numbers.discard(999)
print("Discard missing element:", numbers)

# remove() raises KeyError if the element is missing.
# discard() does nothing if the element is missing.

removed = numbers.pop()

print("Arbitrary removed element:", removed)
print("Remaining:", numbers)

numbers.clear()
print("Clear:", numbers)


# --------------------------------------------------------------
## 10.3 SET OPERATIONS
# --------------------------------------------------------------

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union: all unique elements.
print("Union:", a | b)
print("Union method:", a.union(b))

# Intersection: common elements.
print("Intersection:", a & b)
print("Intersection method:", a.intersection(b))

# Difference: elements in a but not b.
print("Difference A-B:", a - b)
print("Difference B-A:", b - a)

# Symmetric difference: elements in exactly one set.
print("Symmetric difference:", a ^ b)


# --------------------------------------------------------------
## 10.4 SUBSET, SUPERSET AND DISJOINT
# --------------------------------------------------------------

a = {1, 2}
b = {1, 2, 3, 4}
c = {10, 20}

print("Subset:", a.issubset(b))
print("Superset:", b.issuperset(a))
print("Disjoint:", a.isdisjoint(c))
print("Proper subset:", a < b)
print("Proper superset:", b > a)


# --------------------------------------------------------------
## 10.5 PRACTICAL SET APPLICATIONS
# --------------------------------------------------------------

# Example 1: Remove duplicates
numbers = [1, 1, 2, 2, 3]

print("Unique numbers:", list(set(numbers)))

# Preserve first-occurrence order:
print("Ordered unique values:", list(dict.fromkeys(numbers)))

# Example 2: Common skills
required = {"Python", "SQL", "RAG", "Docker"}
candidate = {"Python", "SQL", "RAG", "MCP"}

print("Matching skills:", required & candidate)
print("Missing skills:", required - candidate)
print("Additional skills:", candidate - required)

# Example 3: Fast membership
print("Has Python:", "Python" in candidate)


# ==============================================================
## 11. DICTIONARY - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 11. DICTIONARIES ==========")

# FIRST PRINCIPLE:
# A dictionary maps unique keys to associated values.
#
# PROPERTIES:
# - Mutable
# - Preserves insertion order
# - Unique keys
# - Duplicate values allowed
# - Keys must be hashable
# - Values can be any Python object
#
# SYNTAX:
# dictionary = {key: value}


# --------------------------------------------------------------
## 11.1 CREATION AND ACCESS
# --------------------------------------------------------------

employee = {
    "name": "Harish",
    "role": "AI Engineer",
    "experience": 3
}

print("Dictionary:", employee)
print("Direct access:", employee["name"])
print("Safe access:", employee.get("role"))
print("Missing key:", employee.get("salary"))
print("Default value:", employee.get("salary", 0))

# DIFFERENCE:
# dict[key] raises KeyError for missing keys.
# get() returns None or a specified default.


# --------------------------------------------------------------
## 11.2 ADDING AND UPDATING
# --------------------------------------------------------------

employee["location"] = "Bengaluru"

print("Added location:", employee)

employee["experience"] = 4

print("Updated experience:", employee)

employee.update({
    "skill": "Python",
    "framework": "LangGraph"
})

print("Updated dictionary:", employee)

# Reusing an existing key replaces its previous value.


# --------------------------------------------------------------
## 11.3 REMOVING ITEMS
# --------------------------------------------------------------

employee = {
    "name": "Harish",
    "role": "AI Engineer",
    "experience": 3
}

removed = employee.pop("experience")

print("Removed value:", removed)
print("After pop:", employee)

last_item = employee.popitem()

print("Last inserted item:", last_item)

del employee["name"]

print("After del:", employee)

employee.clear()

print("After clear:", employee)


# --------------------------------------------------------------
## 11.4 KEYS, VALUES AND ITEMS
# --------------------------------------------------------------

employee = {
    "name": "Harish",
    "role": "AI Engineer",
    "experience": 3
}

print("Keys:", list(employee.keys()))
print("Values:", list(employee.values()))
print("Items:", list(employee.items()))

for key in employee:
    print("Key:", key)

for value in employee.values():
    print("Value:", value)

for key, value in employee.items():
    print(f"{key}: {value}")


# --------------------------------------------------------------
## 11.5 SETDEFAULT AND FROMKEYS
# --------------------------------------------------------------

employee = {"name": "Harish"}

employee.setdefault("role", "AI Engineer")
employee.setdefault("name", "Another name")

print("Setdefault:", employee)

skills = dict.fromkeys(["Python", "SQL", "RAG"], 0)

print("Fromkeys:", skills)

# setdefault() inserts a default only if the key is absent.
# fromkeys() assigns the same value object to each key.
# Be careful when using a mutable default value.


# --------------------------------------------------------------
## 11.6 NESTED DICTIONARIES
# --------------------------------------------------------------

employees = {
    "E101": {
        "name": "Harish",
        "skills": ["Python", "RAG"]
    },
    "E102": {
        "name": "Alex",
        "skills": ["SQL", "ML"]
    }
}

print("Nested dictionary:", employees)
print("Employee name:", employees["E101"]["name"])
print("First skill:", employees["E101"]["skills"][0])


# --------------------------------------------------------------
## 11.7 DICTIONARY MERGING
# --------------------------------------------------------------

a = {"Python": 90, "SQL": 80}
b = {"SQL": 95, "RAG": 85}

merged = a | b

print("Merged dictionary:", merged)
print("Original dictionary:", a)

a |= b

print("In-place merge:", a)

# When keys overlap, the right-hand value takes priority.
# Dictionary union operators require Python 3.9+.


# --------------------------------------------------------------
## 11.8 PRACTICAL DICTIONARY APPLICATION
# --------------------------------------------------------------

text = "python ai python rag ai python"

frequency = {}

for word in text.split():
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:", frequency)

# WORKFLOW:
# 1. Split text into words.
# 2. Iterate through each word.
# 3. Retrieve existing count or default to zero.
# 4. Increment the count.
# 5. Store the updated count.


# ==============================================================
## 12. DATA STRUCTURE DIFFERENCES
# ==============================================================

print("\n========== 12. DATA STRUCTURE DIFFERENCES ==========")

# LIST:
# Syntax: [1, 2, 3]
# Ordered: Yes
# Mutable: Yes
# Duplicates: Yes
# Indexing: Yes
# Use case: Changing sequences of data.

# TUPLE:
# Syntax: (1, 2, 3)
# Ordered: Yes
# Mutable: No
# Duplicates: Yes
# Indexing: Yes
# Use case: Fixed records and coordinates.

# SET:
# Syntax: {1, 2, 3}
# Ordered: No guaranteed positional order
# Mutable: Yes
# Duplicates: No
# Indexing: No
# Use case: Unique values and membership.

# DICTIONARY:
# Syntax: {"key": "value"}
# Ordered: Insertion order
# Mutable: Yes
# Duplicates: Unique keys, repeated values allowed
# Indexing: Key-based access
# Use case: Mapping, JSON-like data, lookup tables.

# FROZENSET:
# Immutable set.
# Can be used as a dictionary key.

# --------------------------------------------------------------
## 12.1 MUTABLE VS IMMUTABLE
# --------------------------------------------------------------

# Mutable objects can change after creation.
# Examples: list, dict, set, bytearray.

# Immutable objects cannot change their own value.
# Examples: int, float, complex, bool, str,
# tuple, range, bytes, frozenset and None.

numbers = [1, 2, 3]

before = id(numbers)

numbers.append(4)

print("Mutable list:", numbers)
print("Same object:", before == id(numbers))

text = "Python"
original_text = text

text += " AI"

print("Original string:", original_text)
print("New string:", text)
print("Same object:", text is original_text)


# --------------------------------------------------------------
## 12.2 HASHABLE VS UNHASHABLE
# --------------------------------------------------------------

# A hashable object has a stable hash value during its lifetime
# and supports equality consistently with that hash.
#
# Dictionary keys and set elements must be hashable.
#
# Common hashable objects:
# int, float, str, bytes, frozenset,
# and tuples containing only hashable objects.
#
# Common unhashable objects:
# list, dict, set, bytearray.

print("Integer hash:", hash(100))
print("String hash:", hash("Python"))
print("Tuple hash:", hash((1, 2, 3)))

coordinates = {(10, 20): "Location A"}

print("Tuple dictionary key:", coordinates)

# Invalid:
# {[1, 2]: "value"}


# --------------------------------------------------------------
## 12.3 BASIC TIME COMPLEXITY
# --------------------------------------------------------------

# Operation          List       Tuple      Set       Dict
# --------------------------------------------------------
# Index access       O(1)       O(1)       N/A       N/A
# Membership         O(n)       O(n)       O(1)*     O(1)*
# Key lookup         N/A        N/A        N/A       O(1)*
# Append             O(1)**     N/A        N/A       N/A
# Insert at start    O(n)       N/A        N/A       N/A
# Iteration          O(n)       O(n)       O(n)      O(n)
#
# * Average case for hash-table operations.
#   Worst-case lookup can be O(n).
# ** Amortized time complexity.
#
# Choose a data structure based on the operations required,
# not simply because one is considered faster.


# ==============================================================
## 13. CONDITIONAL STATEMENTS
# ==============================================================

print("\n========== 13. CONDITIONAL STATEMENTS ==========")

# FIRST PRINCIPLE:
# Programs need to make decisions based on conditions.
# Conditional statements control which block gets executed.
#
# WORKFLOW:
# Input -> Evaluate condition -> Choose branch -> Execute
#
# RULES:
# 1. Conditions are evaluated for truthiness.
# 2. Use a colon after if, elif and else.
# 3. Indent the associated block.
# 4. elif and else are optional.
# 5. An if-elif-else chain executes at most one branch.


# --------------------------------------------------------------
## 13.1 SIMPLE IF
# --------------------------------------------------------------

# SYNTAX:
# if condition:
#     statement

age = 28

if age >= 18:
    print("Eligible to vote")


# --------------------------------------------------------------
## 13.2 IF-ELSE
# --------------------------------------------------------------

# SYNTAX:
# if condition:
#     statement_if_true
# else:
#     statement_if_false

number = 7

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# --------------------------------------------------------------
## 13.3 IF-ELIF-ELSE
# --------------------------------------------------------------

marks = 85

if not 0 <= marks <= 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")

# Conditions are checked from top to bottom.
# The first truthy condition wins.
# Therefore condition ordering matters.


# --------------------------------------------------------------
## 13.4 NESTED IF
# --------------------------------------------------------------

experience = 3
python_skill = True

if experience >= 2:
    if python_skill:
        print("Eligible for AI Engineer interview")
    else:
        print("Improve Python skills")
else:
    print("Experience requirement not met")

# Nested if means one decision inside another decision.


# --------------------------------------------------------------
## 13.5 MULTIPLE CONDITIONS
# --------------------------------------------------------------

experience = 3
python_skill = True
sql_skill = True

if experience >= 2 and python_skill and sql_skill:
    print("All requirements satisfied")

if python_skill or sql_skill:
    print("At least one skill available")

if not False:
    print("Negated condition is true")


# --------------------------------------------------------------
## 13.6 INDEPENDENT IF VS ELIF
# --------------------------------------------------------------

number = 15

# Independent if statements:
if number > 0:
    print("Positive")

if number % 3 == 0:
    print("Divisible by 3")

if number % 5 == 0:
    print("Divisible by 5")

# Multiple independent conditions can execute.

# if-elif chain:
if number > 0:
    print("Positive branch")
elif number % 3 == 0:
    print("Divisible by 3 branch")
else:
    print("Other branch")

# Only the first matching branch executes.


# --------------------------------------------------------------
## 13.7 CONDITIONAL EXPRESSION - TERNARY
# --------------------------------------------------------------

# SYNTAX:
# value_if_true if condition else value_if_false

number = 10

result = "Even" if number % 2 == 0 else "Odd"

print("Ternary result:", result)

a = 100
b = 200

maximum = a if a > b else b

print("Maximum:", maximum)


# --------------------------------------------------------------
## 13.8 TRUTHINESS
# --------------------------------------------------------------

items = []

if items:
    print("List contains elements")
else:
    print("List is empty")

name = "Harish"

if name:
    print("Name is available")

result = None

if result is None:
    print("No result available")

# Prefer clear truthiness checks when appropriate.
# if items is generally better than if len(items) > 0.


# --------------------------------------------------------------
## 13.9 MATCH-CASE
# --------------------------------------------------------------

# Structural pattern matching was introduced in Python 3.10.
# It matches a subject against patterns.

command = "start"

match command:
    case "start":
        print("Starting application")
    case "stop":
        print("Stopping application")
    case "restart":
        print("Restarting application")
    case _:
        print("Unknown command")

# Example 2: Multiple patterns
status_code = 201

match status_code:
    case 200 | 201:
        print("Success")
    case 400 | 404:
        print("Client error")
    case 500:
        print("Server error")
    case _:
        print("Unknown status")

# Example 3: Sequence pattern
point = (10, 20)

match point:
    case (0, 0):
        print("Origin")
    case (x, y):
        print(f"Point: x={x}, y={y}")
    case _:
        print("Invalid point")

# match-case supports more than equality checks.
# It can destructure objects and use guarded patterns.


# ==============================================================
## 14. FOR LOOP
# ==============================================================

print("\n========== 14. FOR LOOPS ==========")

# FIRST PRINCIPLE:
# A loop repeats a block of instructions.
# A for loop obtains successive elements from an iterable.
#
# SYNTAX:
# for variable in iterable:
#     statements
#
# WORKFLOW:
# 1. Obtain an iterator from the iterable.
# 2. Retrieve the next element.
# 3. Assign it to the loop variable.
# 4. Execute the loop body.
# 5. Repeat until the iterator is exhausted.


# --------------------------------------------------------------
## 14.1 FOR LOOP WITH RANGE
# --------------------------------------------------------------

for number in range(5):
    print("Number:", number)

# range(stop) starts at zero.
# Stop value is excluded.


# --------------------------------------------------------------
## 14.2 RANGE VARIATIONS
# --------------------------------------------------------------

# range(start, stop, step)

for number in range(1, 6):
    print("Ascending:", number)

for number in range(2, 11, 2):
    print("Step of two:", number)

for number in range(5, 0, -1):
    print("Descending:", number)

# RULES:
# Default start is 0.
# Default step is 1.
# Stop is exclusive.
# Step cannot be zero.


# --------------------------------------------------------------
## 14.3 LOOP THROUGH DATA STRUCTURES
# --------------------------------------------------------------

for skill in ["Python", "SQL", "RAG"]:
    print("List item:", skill)

for number in (10, 20, 30):
    print("Tuple item:", number)

for character in "Python":
    print("Character:", character)

for skill in {"Python", "SQL", "AI"}:
    print("Set item:", skill)

# Set iteration order is not guaranteed.


# --------------------------------------------------------------
## 14.4 DICTIONARY ITERATION
# --------------------------------------------------------------

employee = {
    "name": "Harish",
    "role": "AI Engineer"
}

for key in employee:
    print("Dictionary key:", key)

for value in employee.values():
    print("Dictionary value:", value)

for key, value in employee.items():
    print(f"{key} -> {value}")


# --------------------------------------------------------------
## 14.5 ENUMERATE
# --------------------------------------------------------------

# enumerate() provides an index and corresponding element.

skills = ["Python", "SQL", "RAG"]

for index, skill in enumerate(skills):
    print(index, skill)

for index, skill in enumerate(skills, start=1):
    print("Rank:", index, skill)

# Prefer enumerate() when both index and value are required.


# --------------------------------------------------------------
## 14.6 ZIP - PARALLEL ITERATION
# --------------------------------------------------------------

names = ["Harish", "Alex", "Sam"]
scores = [90, 85, 80]

for name, score in zip(names, scores):
    print(f"{name}: {score}")

# zip() stops at the shortest iterable by default.
# zip(..., strict=True) detects unequal lengths.


# --------------------------------------------------------------
## 14.7 ACCUMULATOR PATTERN
# --------------------------------------------------------------

total = 0

for number in range(1, 6):
    total += number
    print("Current number:", number, "Running total:", total)

print("Final sum:", total)

# WORKFLOW:
# Initialize -> Iterate -> Update -> Return final result


# ==============================================================
## 15. WHILE LOOP
# ==============================================================

print("\n========== 15. WHILE LOOPS ==========")

# FIRST PRINCIPLE:
# A while loop repeats while a condition remains truthy.
#
# SYNTAX:
# while condition:
#     statements
#
# WORKFLOW:
# 1. Initialize state.
# 2. Evaluate condition.
# 3. Execute body if condition is truthy.
# 4. Update state.
# 5. Repeat until condition becomes falsy.


# --------------------------------------------------------------
## 15.1 BASIC WHILE LOOP
# --------------------------------------------------------------

count = 1

while count <= 5:
    print("Count:", count)
    count += 1

# Updating count ensures the loop eventually terminates.


# --------------------------------------------------------------
## 15.2 COUNTDOWN
# --------------------------------------------------------------

count = 5

while count > 0:
    print("Countdown:", count)
    count -= 1

print("Countdown completed")


# --------------------------------------------------------------
## 15.3 ACCUMULATOR WITH WHILE
# --------------------------------------------------------------

number = 1
total = 0

while number <= 5:
    total += number
    number += 1

print("Total:", total)


# --------------------------------------------------------------
## 15.4 CONDITION-BASED RETRIES
# --------------------------------------------------------------

attempt = 0
max_retries = 3
success = False

while attempt < max_retries and not success:
    attempt += 1

    print("Attempt:", attempt)

    # Simulated success on the second attempt.
    if attempt == 2:
        success = True

print("Final success:", success)


# --------------------------------------------------------------
## 15.5 WHILE TRUE WITH BREAK
# --------------------------------------------------------------

count = 0

while True:
    count += 1

    print("Iteration:", count)

    if count == 3:
        break

print("Loop stopped")

# Python has no native do-while loop.
# while True with a conditional break can simulate one.


# --------------------------------------------------------------
## 15.6 FOR VS WHILE
# --------------------------------------------------------------

# FOR:
# Prefer when iterating over an iterable.
# Automatically obtains successive elements.

for number in range(1, 4):
    print("For:", number)

# WHILE:
# Prefer when repetition depends on a changing condition.
# The programmer must ensure termination where required.

number = 1

while number <= 3:
    print("While:", number)
    number += 1

# Both can solve many of the same problems.
# Choose the clearest representation of the problem.


# ==============================================================
## 16. NESTED LOOPS - MULTIPLE LOOPS
# ==============================================================

print("\n========== 16. NESTED LOOPS ==========")

# FIRST PRINCIPLE:
# A nested loop is a loop inside another loop.
#
# For each outer iteration, the inner loop runs
# according to its own iteration or termination rules.
#
# Independent loop lengths n and m:
# Time complexity is generally O(n * m).


# --------------------------------------------------------------
## 16.1 NESTED FOR LOOP
# --------------------------------------------------------------

for i in range(1, 4):
    for j in range(1, 4):
        print(f"i={i}, j={j}")

# Outer loop runs 3 times.
# Inner loop runs 3 times per outer iteration.
# Total inner executions = 3 * 3 = 9.


# --------------------------------------------------------------
## 16.2 NESTED WHILE LOOP
# --------------------------------------------------------------

i = 1

while i <= 3:
    j = 1

    while j <= 3:
        print(f"i={i}, j={j}")
        j += 1

    i += 1

# IMPORTANT:
# Reset the inner loop variable during each outer iteration.


# --------------------------------------------------------------
## 16.3 FOR INSIDE WHILE
# --------------------------------------------------------------

i = 1

while i <= 2:
    for j in range(1, 4):
        print(f"While-for: i={i}, j={j}")

    i += 1


# --------------------------------------------------------------
## 16.4 WHILE INSIDE FOR
# --------------------------------------------------------------

for i in range(1, 3):
    j = 1

    while j <= 3:
        print(f"For-while: i={i}, j={j}")
        j += 1


# --------------------------------------------------------------
## 16.5 PRACTICAL NESTED LOOP APPLICATIONS
# --------------------------------------------------------------

# Example 1: Matrix traversal

matrix = [
    [1, 2],
    [3, 4]
]

for row in matrix:
    for value in row:
        print("Matrix element:", value)

# Example 2: Multiplication tables

for i in range(1, 4):
    for j in range(1, 6):
        print(f"{i} x {j} = {i * j}")

# Example 3: Pattern printing

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")

    print()

# Example 4: Three nested loops

for i in range(2):
    for j in range(2):
        for k in range(2):
            print("Combination:", i, j, k)


# ==============================================================
## 17. LOOPS WITH CONDITIONAL STATEMENTS
# ==============================================================

print("\n========== 17. LOOPS WITH CONDITIONS ==========")

# FIRST PRINCIPLE:
# Loops perform repetition.
# Conditions perform decisions.
# Combining them enables filtering, searching,
# counting, validation and data processing.


# --------------------------------------------------------------
## 17.1 FOR LOOP WITH IF
# --------------------------------------------------------------

for number in range(1, 11):
    if number % 2 == 0:
        print("Even:", number)


# --------------------------------------------------------------
## 17.2 FOR LOOP WITH IF-ELSE
# --------------------------------------------------------------

for number in range(1, 6):
    if number % 2 == 0:
        print(number, "Even")
    else:
        print(number, "Odd")


# --------------------------------------------------------------
## 17.3 FOR LOOP WITH IF-ELIF-ELSE
# --------------------------------------------------------------

numbers = [-10, 0, 5, -3, 8]

for number in numbers:
    if number > 0:
        print(number, "Positive")
    elif number < 0:
        print(number, "Negative")
    else:
        print(number, "Zero")


# --------------------------------------------------------------
## 17.4 WHILE LOOP WITH IF-ELSE
# --------------------------------------------------------------

number = 1

while number <= 5:
    if number % 2 == 0:
        print("Even:", number)
    else:
        print("Odd:", number)

    number += 1


# --------------------------------------------------------------
## 17.5 NESTED LOOP WITH CONDITIONS
# --------------------------------------------------------------

for i in range(1, 4):
    for j in range(1, 4):
        if i == j:
            print("Matching pair:", i, j)

# Only pairs satisfying the condition are printed.


# --------------------------------------------------------------
## 17.6 FILTERING PATTERN
# --------------------------------------------------------------

numbers = [10, 15, 20, 25, 30]

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Filtered numbers:", even_numbers)

# WORKFLOW:
# Initialize result -> Iterate -> Check -> Store


# --------------------------------------------------------------
## 17.7 COUNTING PATTERN
# --------------------------------------------------------------

text = "Artificial Intelligence"

vowel_count = 0

for character in text.lower():
    if character in "aeiou":
        vowel_count += 1

print("Vowel count:", vowel_count)


# --------------------------------------------------------------
## 17.8 SEARCHING PATTERN
# --------------------------------------------------------------

numbers = [10, 30, 50, 70]
target = 50
found = False

for number in numbers:
    if number == target:
        found = True
        break

print("Target found:", found)


# --------------------------------------------------------------
## 17.9 MAXIMUM FINDING PATTERN
# --------------------------------------------------------------

numbers = [10, 50, 20, 90, 40]

maximum = numbers[0]

for number in numbers:
    if number > maximum:
        maximum = number

print("Maximum:", maximum)

# Initialize from the first element instead of zero.
# This also works for lists containing negative numbers.
# An empty list requires separate handling.


# ==============================================================
## 18. LOOP CONTROL STATEMENTS
# ==============================================================

print("\n========== 18. LOOP CONTROL ==========")

# break: exits the nearest enclosing loop.
# continue: skips the remainder of the current iteration.
# pass: does nothing; acts as a syntactic placeholder.


# --------------------------------------------------------------
## 18.1 BREAK
# --------------------------------------------------------------

for number in range(1, 10):
    if number == 5:
        break

    print("Before break:", number)

print("Loop terminated")


# --------------------------------------------------------------
## 18.2 CONTINUE
# --------------------------------------------------------------

for number in range(1, 6):
    if number == 3:
        continue

    print("After filtering:", number)

# 3 is skipped, but the loop continues.


# --------------------------------------------------------------
## 18.3 PASS
# --------------------------------------------------------------

for number in range(1, 4):
    if number == 2:
        pass

    print("Pass does not skip:", number)

# pass is not equivalent to continue.
# It performs no operation.


# --------------------------------------------------------------
## 18.4 FOR-ELSE
# --------------------------------------------------------------

numbers = [10, 20, 30]
target = 100

for number in numbers:
    if number == target:
        print("Found target")
        break
else:
    print("Target not found")

# Loop else executes when the loop finishes without break.
# It also executes if the loop has zero iterations.


# --------------------------------------------------------------
## 18.5 WHILE-ELSE
# --------------------------------------------------------------

count = 1

while count <= 3:
    print("Count:", count)
    count += 1
else:
    print("While loop finished normally")


# --------------------------------------------------------------
## 18.6 BREAK IN NESTED LOOPS
# --------------------------------------------------------------

for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break

        print("Nested break:", i, j)

# break exits only the nearest enclosing loop.


# --------------------------------------------------------------
## 18.7 SAFE CONTINUE IN WHILE LOOP
# --------------------------------------------------------------

count = 0

while count < 5:
    count += 1

    if count == 3:
        continue

    print("While continue:", count)

# Update the loop variable before continue when necessary.
# Otherwise, the condition may never become false.


# ==============================================================
## 19. COMPREHENSIONS
# ==============================================================

print("\n========== 19. COMPREHENSIONS ==========")

# FIRST PRINCIPLE:
# Comprehensions provide concise ways to construct collections
# from iterables using transformations and optional filtering.


# --------------------------------------------------------------
## 19.1 LIST COMPREHENSION
# --------------------------------------------------------------

# SYNTAX:
# [expression for item in iterable]

squares = [number ** 2 for number in range(1, 6)]

print("Squares:", squares)

# Equivalent traditional loop:

squares = []

for number in range(1, 6):
    squares.append(number ** 2)

print("Traditional loop:", squares)


# --------------------------------------------------------------
## 19.2 LIST COMPREHENSION WITH IF
# --------------------------------------------------------------

# SYNTAX:
# [expression for item in iterable if condition]

even_numbers = [
    number for number in range(1, 11)
    if number % 2 == 0
]

print("Even numbers:", even_numbers)


# --------------------------------------------------------------
## 19.3 COMPREHENSION WITH IF-ELSE
# --------------------------------------------------------------

# SYNTAX:
# [value_if_true if condition else value_if_false
#  for item in iterable]

labels = [
    "Even" if number % 2 == 0 else "Odd"
    for number in range(1, 6)
]

print("Labels:", labels)

# Filtering if appears after the for clause.
# Conditional expression appears before the for clause.


# --------------------------------------------------------------
## 19.4 SET COMPREHENSION
# --------------------------------------------------------------

numbers = [1, 1, 2, 2, 3]

unique_squares = {number ** 2 for number in numbers}

print("Unique squares:", unique_squares)


# --------------------------------------------------------------
## 19.5 DICTIONARY COMPREHENSION
# --------------------------------------------------------------

squares = {
    number: number ** 2
    for number in range(1, 6)
}

print("Square mapping:", squares)

even_squares = {
    number: number ** 2
    for number in range(1, 11)
    if number % 2 == 0
}

print("Even square mapping:", even_squares)


# --------------------------------------------------------------
## 19.6 NESTED COMPREHENSION
# --------------------------------------------------------------

matrix = [[1, 2], [3, 4], [5, 6]]

flattened = [
    value
    for row in matrix
    for value in row
]

print("Flattened matrix:", flattened)

# Order follows the equivalent nested for loops.


# --------------------------------------------------------------
## 19.7 GENERATOR EXPRESSION
# --------------------------------------------------------------

# Parentheses create a generator expression,
# not a tuple comprehension.

generator = (number ** 2 for number in range(1, 6))

print("Generator object:", generator)
print("Generated values:", list(generator))

# Generator expressions produce values lazily.
# Convert to tuple explicitly if required.

result = tuple(number ** 2 for number in range(1, 6))

print("Tuple result:", result)


# ==============================================================
## 20. FUNCTIONS - COMPLETE FOUNDATION
# ==============================================================

print("\n========== 20. FUNCTIONS ==========")

# FIRST PRINCIPLE:
# A function is a reusable unit of behavior.
#
# It can accept inputs, perform operations and return a result.
#
# WORKFLOW:
# Input -> Function parameters -> Processing -> Return value
#
# WHY FUNCTIONS?
# 1. Reusability
# 2. Modularity
# 3. Readability
# 4. Easier testing
# 5. Easier debugging
#
# SYNTAX:
# def function_name(parameters):
#     statements
#     return result
#
# RULES:
# 1. Define functions using def.
# 2. Use valid identifier names.
# 3. Parameters are optional.
# 4. Function body must be indented.
# 5. Call the function using parentheses.
# 6. A function without an explicit return returns None.


# --------------------------------------------------------------
## 20.1 FUNCTION WITHOUT PARAMETERS
# --------------------------------------------------------------

def greet():
    print("Hello, Python!")


greet()
greet()

# Defining a function creates a function object.
# Calling it executes its body.


# --------------------------------------------------------------
## 20.2 FUNCTION WITH PARAMETERS
# --------------------------------------------------------------

def greet_user(name):
    print(f"Hello, {name}")


greet_user("Harish")
greet_user("Developer")

# PARAMETER:
# Variable declared in the function definition.
#
# ARGUMENT:
# Actual value supplied during the function call.


# --------------------------------------------------------------
## 20.3 FUNCTION WITH RETURN
# --------------------------------------------------------------

def add(a, b):
    return a + b


result = add(10, 20)

print("Returned result:", result)
print("Another result:", add(100, 200))


# --------------------------------------------------------------
## 20.4 PRINT VS RETURN
# --------------------------------------------------------------

def print_sum(a, b):
    print("Printed result:", a + b)


def return_sum(a, b):
    return a + b


result1 = print_sum(10, 20)
result2 = return_sum(10, 20)

print("print_sum returned:", result1)
print("return_sum returned:", result2)
print("Reusable calculation:", result2 * 2)

# print() displays information.
# return sends a value back to the caller.
# A returned value can be stored and reused.


# --------------------------------------------------------------
## 20.5 RETURNING MULTIPLE VALUES
# --------------------------------------------------------------

def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


result = calculate(20, 10)

print("Returned tuple:", result)

add_result, sub_result, mul_result = result

print("Addition:", add_result)
print("Subtraction:", sub_result)
print("Multiplication:", mul_result)

# Multiple comma-separated return values are packed into a tuple.


# --------------------------------------------------------------
## 20.6 FUNCTION WITH CONDITIONAL STATEMENTS
# --------------------------------------------------------------

def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


print("10:", check_number(10))
print("-5:", check_number(-5))
print("0:", check_number(0))

# return immediately exits the current function call.


# --------------------------------------------------------------
## 20.7 FUNCTION WITH LOOPS
# --------------------------------------------------------------

def calculate_total(numbers):
    total = 0

    for number in numbers:
        total += number

    return total


print("Total:", calculate_total([10, 20, 30]))


def filter_even(numbers):
    result = []

    for number in numbers:
        if number % 2 == 0:
            result.append(number)

    return result


print("Even numbers:", filter_even([1, 2, 3, 4, 5, 6]))


# --------------------------------------------------------------
## 20.8 DOCSTRINGS AND TYPE HINTS
# --------------------------------------------------------------

def calculate_salary(monthly_salary: float) -> float:
    """Calculate annual salary from monthly salary."""
    return monthly_salary * 12


print("Annual salary:", calculate_salary(50000))
print("Function documentation:", calculate_salary.__doc__)
print("Type hints:", calculate_salary.__annotations__)

# Docstrings describe function behavior.
# Type hints communicate expected types.
# Python does not automatically enforce ordinary type hints.


# ==============================================================
## 21. FUNCTION ARGUMENTS - ALL MAJOR TYPES
# ==============================================================

print("\n========== 21. FUNCTION ARGUMENTS ==========")

# Main argument and parameter concepts:
# 1. Positional arguments
# 2. Keyword arguments
# 3. Default parameter values
# 4. Variable positional arguments (*args)
# 5. Variable keyword arguments (**kwargs)
# 6. Positional-only parameters
# 7. Keyword-only parameters


# --------------------------------------------------------------
## 21.1 POSITIONAL ARGUMENTS
# --------------------------------------------------------------

def subtract(a, b):
    return a - b


print("10 - 5:", subtract(10, 5))
print("5 - 10:", subtract(5, 10))

# Values are assigned according to position.
# Argument order matters.


# --------------------------------------------------------------
## 21.2 KEYWORD ARGUMENTS
# --------------------------------------------------------------

def employee_details(name, role):
    return f"{name} works as {role}"


print(employee_details(name="Harish", role="AI Engineer"))

print(employee_details(role="AI Engineer", name="Harish"))

# Keyword arguments identify parameters by name.


# --------------------------------------------------------------
## 21.3 DEFAULT PARAMETER VALUES
# --------------------------------------------------------------

def greet(name="Developer"):
    return f"Hello, {name}"


print("Default:", greet())
print("Custom:", greet("Harish"))

# Default values are used when arguments are omitted.


# --------------------------------------------------------------
## 21.4 VARIABLE POSITIONAL ARGUMENTS - *args
# --------------------------------------------------------------

# *args collects extra positional arguments into a tuple.

def calculate_sum(*args):
    print("Received arguments:", args)
    print("Argument type:", type(args).__name__)

    return sum(args)


print("Two values:", calculate_sum(10, 20))
print("Four values:", calculate_sum(10, 20, 30, 40))
print("No values:", calculate_sum())


# --------------------------------------------------------------
## 21.5 VARIABLE KEYWORD ARGUMENTS - **kwargs
# --------------------------------------------------------------

# **kwargs collects extra keyword arguments into a dictionary.

def display_details(**kwargs):
    print("Argument type:", type(kwargs).__name__)

    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_details(
    name="Harish",
    role="AI Engineer",
    skill="Python"
)


# --------------------------------------------------------------
## 21.6 COMBINING PARAMETER TYPES
# --------------------------------------------------------------

def profile(name, *skills, location="Bengaluru", **details):
    print("Name:", name)
    print("Skills:", skills)
    print("Location:", location)
    print("Additional details:", details)


profile(
    "Harish",
    "Python",
    "RAG",
    "MCP",
    location="Bengaluru",
    experience=3,
    available=True
)

# GENERAL PARAMETER ORDER:
# Positional-only parameters /
# Positional-or-keyword parameters
# *args or bare *
# Keyword-only parameters
# **kwargs


# --------------------------------------------------------------
## 21.7 POSITIONAL-ONLY PARAMETERS
# --------------------------------------------------------------

# Parameters before / must be passed positionally.

def divide(a, b, /):
    return a / b


print("Positional-only:", divide(20, 5))

# Invalid:
# divide(a=20, b=5)


# --------------------------------------------------------------
## 21.8 KEYWORD-ONLY PARAMETERS
# --------------------------------------------------------------

# Parameters after * must be supplied by keyword.

def configure_model(*, model, temperature=0.5):
    return {
        "model": model,
        "temperature": temperature
    }


print("Model configuration:",
      configure_model(model="example-model", temperature=0.2))

# Invalid:
# configure_model("example-model", 0.2)


# --------------------------------------------------------------
## 21.9 ARGUMENT UNPACKING
# --------------------------------------------------------------

def add(a, b):
    return a + b


numbers = [10, 20]

print("Positional unpacking:", add(*numbers))

values = {"a": 100, "b": 200}

print("Keyword unpacking:", add(**values))

# * unpacks an iterable into positional arguments.
# ** unpacks a mapping into keyword arguments.


# --------------------------------------------------------------
## 21.10 MUTABLE DEFAULT ARGUMENT PROBLEM
# --------------------------------------------------------------

# Default argument objects are evaluated once,
# when the function definition executes.

def bad_add_item(item, items=[]):
    items.append(item)
    return items


print("Bad first call:", bad_add_item("Python"))
print("Bad second call:", bad_add_item("SQL"))

# Both calls share the same default list.

# Recommended approach:

def good_add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)

    return items


print("Good first call:", good_add_item("Python"))
print("Good second call:", good_add_item("SQL"))


# --------------------------------------------------------------
## 21.11 HOW PYTHON PASSES ARGUMENTS
# --------------------------------------------------------------

# Python uses object sharing, also called call by assignment.
# Function parameters are bound to the supplied objects.
#
# Mutating a shared mutable object can affect the caller.
# Rebinding a local parameter does not rebind the caller's name.

def modify_list(items):
    items.append(100)


numbers = [10, 20]

modify_list(numbers)

print("Mutated original:", numbers)


def reassign_list(items):
    items = [999]


reassign_list(numbers)

print("After local reassignment:", numbers)


# ==============================================================
## 22. VARIABLE SCOPE - LEGB RULE
# ==============================================================

print("\n========== 22. VARIABLE SCOPE ==========")

# FIRST PRINCIPLE:
# Scope determines where a name can be accessed.
#
# LEGB lookup order:
# L - Local
# E - Enclosing
# G - Global
# B - Built-in


# --------------------------------------------------------------
## 22.1 LOCAL SCOPE
# --------------------------------------------------------------

def local_example():
    local_value = 100
    print("Local value:", local_value)


local_example()

# local_value is not directly accessible outside the function.


# --------------------------------------------------------------
## 22.2 GLOBAL SCOPE
# --------------------------------------------------------------

global_value = 200


def read_global():
    print("Global value:", global_value)


read_global()


# --------------------------------------------------------------
## 22.3 LOCAL SHADOWING
# --------------------------------------------------------------

value = 100


def shadow_example():
    value = 500
    print("Local value:", value)


shadow_example()

print("Global value:", value)

# Local assignment creates a local binding by default.


# --------------------------------------------------------------
## 22.4 GLOBAL KEYWORD
# --------------------------------------------------------------

counter = 0


def increment():
    global counter
    counter += 1


increment()
increment()

print("Updated global counter:", counter)

# global permits rebinding a module-level name.
# Prefer returning values rather than unnecessary global state.


# --------------------------------------------------------------
## 22.5 ENCLOSING SCOPE AND NONLOCAL
# --------------------------------------------------------------

def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    print("First inner call:", inner())
    print("Second inner call:", inner())


outer()

# nonlocal rebinds a name in an enclosing function scope.


# --------------------------------------------------------------
## 22.6 BUILT-IN SCOPE
# --------------------------------------------------------------

numbers = [10, 20, 30]

print("Built-in len:", len(numbers))
print("Built-in sum:", sum(numbers))

# Avoid shadowing built-in names.
# Bad examples:
# list = [1, 2, 3]
# sum = 100
# str = "Python"


# ==============================================================
## 23. RECURSION
# ==============================================================

print("\n========== 23. RECURSION ==========")

# FIRST PRINCIPLE:
# Recursion solves a problem by calling a function
# on a smaller or simpler version of the same problem.
#
# REQUIRED COMPONENTS:
# 1. Base case - stops recursion.
# 2. Recursive case - reduces the problem.
# 3. Progress towards the base case.
#
# WORKFLOW:
# Function call -> Base case check -> Smaller problem
# -> Return results through previous calls.


# --------------------------------------------------------------
## 23.1 RECURSIVE COUNTDOWN
# --------------------------------------------------------------

def countdown(number):
    if number <= 0:
        print("Completed")
        return

    print(number)

    countdown(number - 1)


countdown(5)


# --------------------------------------------------------------
## 23.2 FACTORIAL
# --------------------------------------------------------------

# Factorial:
# 5! = 5 * 4 * 3 * 2 * 1
# 0! = 1

def factorial(number):
    if number < 0:
        raise ValueError("Factorial requires a non-negative integer")

    if number <= 1:
        return 1

    return number * factorial(number - 1)


print("Factorial of 5:", factorial(5))

# Assumes an integer input.
# Time complexity: O(n).
# Recursive call stack space: O(n).


# --------------------------------------------------------------
## 23.3 SUM USING RECURSION
# --------------------------------------------------------------

def recursive_sum(number):
    if number <= 0:
        return 0

    return number + recursive_sum(number - 1)


print("Recursive sum:", recursive_sum(5))


# --------------------------------------------------------------
## 23.4 FIBONACCI
# --------------------------------------------------------------

def fibonacci(number):
    if number < 0:
        raise ValueError("Use a non-negative integer")

    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)


print("Fibonacci at index 6:", fibonacci(6))

# Naive recursive Fibonacci repeats calculations.
# It has exponential time complexity.
# Iteration or memoization is more efficient.


# --------------------------------------------------------------
## 23.5 RECURSION VS ITERATION
# --------------------------------------------------------------

def factorial_iterative(number):
    if number < 0:
        raise ValueError("Use a non-negative integer")

    result = 1

    for value in range(1, number + 1):
        result *= value

    return result


print("Recursive factorial:", factorial(5))
print("Iterative factorial:", factorial_iterative(5))

# RECURSION:
# Uses repeated function calls and call-stack memory.
# Useful for trees, divide-and-conquer and recursive structures.
#
# ITERATION:
# Uses loops.
# Often avoids recursive call-stack overhead.
#
# Python has a recursion depth limit.


# ==============================================================
## 24. LAMBDA FUNCTIONS
# ==============================================================

print("\n========== 24. LAMBDA FUNCTIONS ==========")

# FIRST PRINCIPLE:
# A lambda expression creates a small function object
# without requiring a def statement.
#
# SYNTAX:
# lambda parameters: expression
#
# RULES:
# 1. Can accept multiple arguments.
# 2. Contains one expression.
# 3. Returns the expression result automatically.
# 4. Cannot contain ordinary statements such as return.
# 5. Best suited for short operations and callback arguments.


# --------------------------------------------------------------
## 24.1 BASIC LAMBDA
# --------------------------------------------------------------

square = lambda number: number ** 2

print("Lambda square:", square(5))

# Equivalent normal function:

def square_normal(number):
    return number ** 2


print("Normal function square:", square_normal(5))


# --------------------------------------------------------------
## 24.2 MULTIPLE PARAMETERS
# --------------------------------------------------------------

add = lambda a, b: a + b
multiply = lambda a, b: a * b

print("Lambda addition:", add(10, 20))
print("Lambda multiplication:", multiply(5, 6))


# --------------------------------------------------------------
## 24.3 LAMBDA WITH CONDITIONAL EXPRESSION
# --------------------------------------------------------------

check_even = lambda number: (
    "Even" if number % 2 == 0 else "Odd"
)

print("10:", check_even(10))
print("7:", check_even(7))

maximum = lambda a, b: a if a > b else b

print("Maximum:", maximum(10, 20))


# --------------------------------------------------------------
## 24.4 LAMBDA WITH SORTING
# --------------------------------------------------------------

employees = [
    {"name": "Harish", "salary": 70000},
    {"name": "Alex", "salary": 50000},
    {"name": "Sam", "salary": 90000}
]

sorted_employees = sorted(
    employees,
    key=lambda employee: employee["salary"]
)

print("Ascending salary:", sorted_employees)

descending = sorted(
    employees,
    key=lambda employee: employee["salary"],
    reverse=True
)

print("Descending salary:", descending)

# The key function determines the sorting value.
# Lambda is convenient for small temporary key functions.


# --------------------------------------------------------------
## 24.5 DEF VS LAMBDA
# --------------------------------------------------------------

# DEF:
# Named function definition.
# Supports multiple statements.
# Supports explicit return.
# Supports docstrings and parameter annotations.
# Preferred for complex and reusable logic.

# LAMBDA:
# Function-producing expression.
# Restricted to a single expression.
# Implicit return.
# Useful for short callbacks.
#
# Both create callable function objects.
# Lambda is not inherently faster than def.
#
# Named lambda assignments above are for learning.
# For named reusable functions, prefer def.


# ==============================================================
## 25. MAP, FILTER AND REDUCE
# ==============================================================

print("\n========== 25. MAP, FILTER AND REDUCE ==========")

# FIRST PRINCIPLE:
# Common data processing operations:
#
# Transform - apply an operation to each element.
# Filter    - retain elements satisfying a condition.
# Reduce    - combine elements into a single result.


# --------------------------------------------------------------
## 25.1 MAP
# --------------------------------------------------------------

# SYNTAX:
# map(function, iterable)
#
# Applies a function to each element.
# Returns a lazy map iterator.

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))

print("Map squares:", squares)

# Example 2: Type conversion
values = ["10", "20", "30"]

print("Converted integers:", list(map(int, values)))

# Example 3: Multiple iterables
a = [1, 2, 3]
b = [10, 20, 30]

result = list(map(lambda x, y: x + y, a, b))

print("Parallel addition:", result)

# Multiple-iterable map stops at the shortest by default.


# --------------------------------------------------------------
## 25.2 FILTER
# --------------------------------------------------------------

# SYNTAX:
# filter(function, iterable)
#
# Retains elements for which the function returns a truthy value.
# Returns a lazy filter iterator.

numbers = [1, 2, 3, 4, 5, 6]

even_numbers = list(
    filter(lambda x: x % 2 == 0, numbers)
)

print("Filtered even numbers:", even_numbers)

# Example 2: Positive numbers
numbers = [-10, 0, 5, -3, 20]

positive = list(filter(lambda x: x > 0, numbers))

print("Positive numbers:", positive)

# Example 3: Remove falsy values
values = [0, 1, "", "Python", None, False, True]

print("Truthy values:", list(filter(None, values)))


# --------------------------------------------------------------
## 25.3 REDUCE
# --------------------------------------------------------------

# SYNTAX:
# reduce(function, iterable, initializer)
#
# Repeatedly combines an accumulator and the next element.
# Returns a single accumulated result.

from functools import reduce

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers, 0)

print("Reduced sum:", total)

# Example 2: Product
product = reduce(lambda a, b: a * b, numbers, 1)

print("Reduced product:", product)

# Example 3: Maximum
maximum = reduce(
    lambda a, b: a if a > b else b,
    numbers
)

print("Reduced maximum:", maximum)

# Without an initializer, reduce requires a non-empty iterable.
# Prefer sum(), max() or other specialized built-ins when suitable.


# --------------------------------------------------------------
## 25.4 MAP VS FILTER VS REDUCE
# --------------------------------------------------------------

numbers = [1, 2, 3, 4, 5]

print("Original:", numbers)

print("Map:", list(map(lambda x: x * 2, numbers)))

print("Filter:", list(filter(lambda x: x > 3, numbers)))

print("Reduce:", reduce(lambda a, b: a + b, numbers, 0))

# MAP:
# Transforms elements.
# One iterable produces one output per input element.

# FILTER:
# Selects elements.
# Output length is less than or equal to input length.

# REDUCE:
# Combines elements into one accumulated result.


# --------------------------------------------------------------
## 25.5 COMPLETE DATA PROCESSING WORKFLOW
# --------------------------------------------------------------

# Problem:
# Select positive numbers.
# Square each selected number.
# Calculate the total.

numbers = [-3, -2, 0, 1, 2, 3]

positive_numbers = list(
    filter(lambda x: x > 0, numbers)
)

squared_numbers = list(
    map(lambda x: x ** 2, positive_numbers)
)

total = reduce(
    lambda a, b: a + b,
    squared_numbers,
    0
)

print("Input:", numbers)
print("Filtered:", positive_numbers)
print("Transformed:", squared_numbers)
print("Final result:", total)

# Alternative using a generator expression:

result = sum(
    number ** 2
    for number in numbers
    if number > 0
)

print("Alternative result:", result)


# ==============================================================
## FINAL INTEGRATED FOUNDATION PRACTICE
# ==============================================================

print("\n========== FINAL FOUNDATION PROJECT ==========")

# PROJECT: AI ENGINEER SKILL ANALYSER
#
# Concepts used:
# - Variables
# - Strings
# - Lists
# - Dictionaries
# - Sets
# - Operators
# - Conditions
# - Loops
# - Functions
# - Comprehensions
# - Lambda
# - Map and filter


def analyse_candidate(candidate, required_skills):

    candidate_skills = set(candidate["skills"])
    required_skills = set(required_skills)

    matched = candidate_skills & required_skills
    missing = required_skills - candidate_skills

    if required_skills:
        match_percentage = (
            len(matched) / len(required_skills)
        ) * 100
    else:
        match_percentage = 100.0

    if match_percentage >= 80:
        status = "Strong Match"
    elif match_percentage >= 60:
        status = "Moderate Match"
    else:
        status = "Needs Improvement"

    return {
        "name": candidate["name"],
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "match_percentage": round(match_percentage, 2),
        "status": status
    }


candidates = [
    {
        "name": "Harish",
        "skills": ["Python", "SQL", "RAG", "MCP"]
    },
    {
        "name": "Alex",
        "skills": ["Python", "SQL"]
    },
    {
        "name": "Sam",
        "skills": ["Python", "RAG", "Docker"]
    }
]

required_skills = [
    "Python",
    "SQL",
    "RAG",
    "MCP",
    "Docker"
]

results = [
    analyse_candidate(candidate, required_skills)
    for candidate in candidates
]

ranked_results = sorted(
    results,
    key=lambda result: result["match_percentage"],
    reverse=True
)

for result in ranked_results:

    print("\nCandidate:", result["name"])
    print("Matched skills:", result["matched_skills"])
    print("Missing skills:", result["missing_skills"])
    print("Skill match:", result["match_percentage"], "%")
    print("Status:", result["status"])

# NOTE:
# This is a simple skill-overlap demonstration,
# not a validated hiring or ATS scoring system.


# ==============================================================
## END OF PYTHON FOUNDATIONS
# ==============================================================

print("\n" + "=" * 60)
print("PYTHON FOUNDATIONS EXECUTION COMPLETED")
print("=" * 60)

# FINAL LEARNING CHECKLIST:
#
# Can I explain every concept without reading?
# Can I write the syntax independently?
# Can I predict the output before execution?
# Can I explain why the output occurs?
# Can I identify errors and debug them?
# Can I solve a different problem using the same concept?
# Can I explain the time and space complexity where relevant?
#
# Understand -> Recall -> Implement -> Debug -> Explain -> Repeat