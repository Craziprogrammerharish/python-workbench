# ============================================================
# PYTHON FUNCTIONS - 50 FOUNDATION EXAMPLES
# ============================================================
# Definition:
# A function is a reusable block of code that performs a task.
#
# First Principle:
# INPUT -> PROCESS -> OUTPUT
#
# Syntax:
# def function_name(parameters):
#     statements
#     return result
#
# Rules:
# 1. Use the def keyword to define a function.
# 2. Function names are case-sensitive.
# 3. Function names cannot start with a number.
# 4. Use parentheses and a colon.
# 5. Use consistent indentation (recommended: 4 spaces).
# 6. Parameters and return statements are optional.
# 7. The function body executes when the function is called.
# 8. A function without an explicit return returns None.
#
# Types:
# Built-in, user-defined, lambda, recursive, nested,
# higher-order, generator and asynchronous functions.
# ============================================================


# ============================================================
# 01. DEFINING AND CALLING A FUNCTION
# ============================================================

print("\n01. Defining and Calling a Function")

def greet():
    print("Hello, Python!")

greet()

# def creates the function.
# greet() calls and executes the function.


# ============================================================
# 02. FUNCTION REUSABILITY
# ============================================================

print("\n02. Function Reusability")

def welcome():
    print("Welcome to Python Practice")

welcome()
welcome()
welcome()

# Define once, execute multiple times.


# ============================================================
# 03. FUNCTION WITH ONE PARAMETER
# ============================================================

print("\n03. Single Parameter")

def greet_user(name):
    print("Hello", name)

greet_user("Harish")
greet_user("Python")

# name is a parameter.
# "Harish" is an argument.


# ============================================================
# 04. FUNCTION WITH MULTIPLE PARAMETERS
# ============================================================

print("\n04. Multiple Parameters")

def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details("Arun", 25, "Python")

# Parameters receive values from arguments.


# ============================================================
# 05. FUNCTION WITH RETURN VALUE
# ============================================================

print("\n05. Return Value")

def add(a, b):
    return a + b

result = add(10, 20)
print("Result:", result)

# Workflow:
# a = 10, b = 20
# Process: 10 + 20
# Return: 30


# ============================================================
# 06. PRINT VS RETURN
# ============================================================

print("\n06. Print vs Return")

def print_result(a, b):
    print(a + b)

def return_result(a, b):
    return a + b

x = print_result(10, 20)
y = return_result(10, 20)

print("Print function returned:", x)
print("Return function returned:", y)

# print() displays a value.
# return sends a value back to the caller.
# A function without return implicitly returns None.


# ============================================================
# 07. FUNCTION WITHOUT PARAMETERS WITH RETURN
# ============================================================

print("\n07. No Parameters with Return")

def get_language():
    return "Python"

language = get_language()
print(language)

# A function can return a value without receiving input.


# ============================================================
# 08. MULTIPLE RETURN VALUES
# ============================================================

print("\n08. Multiple Return Values")

def calculate(a, b):
    return a + b, a - b, a * b

addition, subtraction, multiplication = calculate(20, 10)

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

# Python packs multiple returned values into a tuple.


# ============================================================
# 09. POSITIONAL ARGUMENTS
# ============================================================

print("\n09. Positional Arguments")

def subtract(a, b):
    return a - b

print(subtract(20, 10))
print(subtract(10, 20))

# Arguments are assigned according to their position.
# Changing the order can change the result.


# ============================================================
# 10. KEYWORD ARGUMENTS
# ============================================================

print("\n10. Keyword Arguments")

def employee(name, role):
    print(name, "-", role)

employee(name="Arun", role="AI Engineer")
employee(role="Developer", name="Kumar")

# Arguments are assigned using parameter names.
# Keyword argument order does not matter here.


# ============================================================
# 11. DEFAULT PARAMETERS
# ============================================================

print("\n11. Default Parameters")

def greet_person(name, message="Good Morning"):
    print(message, name)

greet_person("Harish")
greet_person("Arun", "Welcome")

# Default values are used when arguments are omitted.


# ============================================================
# 12. MIXED ARGUMENTS
# ============================================================

print("\n12. Mixed Arguments")

def profile(name, experience, role="Engineer"):
    print(name, experience, role)

profile("Harish", experience=3, role="AI Engineer")
profile("Arun", 2)

# Ordinary positional arguments precede keyword arguments.
# Required positional-or-keyword parameters generally
# precede parameters with default values.


# ============================================================
# 13. VARIABLE POSITIONAL ARGUMENTS - *args
# ============================================================

print("\n13. Variable Positional Arguments")

def total(*numbers):
    print("Arguments:", numbers)
    print("Type:", type(numbers))
    return sum(numbers)

print(total(10, 20))
print(total(10, 20, 30, 40))
print(total())

# *args collects additional positional arguments into a tuple.
# The name args is conventional, not mandatory.


# ============================================================
# 14. VARIABLE KEYWORD ARGUMENTS - **kwargs
# ============================================================

print("\n14. Variable Keyword Arguments")

def display_details(**details):
    print("Type:", type(details))

    for key, value in details.items():
        print(key, ":", value)

display_details(
    name="Harish",
    role="AI Engineer",
    language="Python"
)

# **kwargs collects additional keyword arguments into a dict.


# ============================================================
# 15. COMBINING PARAMETERS
# ============================================================

print("\n15. Combining Parameters")

def candidate(name, *skills, location="Bengaluru", **details):
    print("Name:", name)
    print("Skills:", skills)
    print("Location:", location)
    print("Details:", details)

candidate(
    "Harish",
    "Python",
    "SQL",
    "RAG",
    location="Bengaluru",
    experience=3
)

# Order:
# Regular parameters -> *args -> keyword-only -> **kwargs


# ============================================================
# 16. POSITIONAL-ONLY PARAMETERS
# ============================================================

print("\n16. Positional-Only Parameters")

def divide(a, b, /):
    return a / b

print(divide(100, 5))

# Parameters before / must be passed positionally.
# divide(a=100, b=5) would raise TypeError.


# ============================================================
# 17. KEYWORD-ONLY PARAMETERS
# ============================================================

print("\n17. Keyword-Only Parameters")

def create_user(name, *, role, active=True):
    print(name, role, active)

create_user("Harish", role="Engineer")

# Parameters after * must be passed by keyword.


# ============================================================
# 18. ARGUMENT UNPACKING - LIST AND TUPLE
# ============================================================

print("\n18. Positional Argument Unpacking")

def multiply(a, b, c):
    return a * b * c

numbers = [2, 3, 4]
values = (5, 6, 7)

print(multiply(*numbers))
print(multiply(*values))

# * unpacks iterable elements into positional arguments.


# ============================================================
# 19. ARGUMENT UNPACKING - DICTIONARY
# ============================================================

print("\n19. Keyword Argument Unpacking")

def introduce(name, role):
    print(name, "-", role)

person = {
    "name": "Harish",
    "role": "AI Engineer"
}

introduce(**person)

# ** unpacks dictionary entries into keyword arguments.
# Dictionary keys must match accepted parameter names.


# ============================================================
# 20. FUNCTION WITH IF STATEMENT
# ============================================================

print("\n20. Function with If")

def check_positive(number):
    if number > 0:
        return "Positive"

    return "Not Positive"

print(check_positive(10))
print(check_positive(-5))


# ============================================================
# 21. FUNCTION WITH IF-ELSE
# ============================================================

print("\n21. Even or Odd")

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(10))
print(check_even_odd(7))

# % returns the remainder.


# ============================================================
# 22. FUNCTION WITH IF-ELIF-ELSE
# ============================================================

print("\n22. Grade Calculator")

def calculate_grade(mark):
    if mark < 0 or mark > 100:
        return "Invalid Mark"
    elif mark >= 90:
        return "Grade A"
    elif mark >= 75:
        return "Grade B"
    elif mark >= 50:
        return "Grade C"
    else:
        return "Fail"

print(calculate_grade(95))
print(calculate_grade(80))
print(calculate_grade(35))
print(calculate_grade(120))

# Conditions are checked from top to bottom.
# Only the first matching branch executes.


# ============================================================
# 23. FUNCTION WITH NESTED CONDITIONS
# ============================================================

print("\n23. Nested Conditions")

def check_eligibility(age, experience):
    if age >= 18:
        if experience >= 2:
            return "Eligible"
        else:
            return "Experience Required"
    else:
        return "Age Requirement Not Met"

print(check_eligibility(25, 3))
print(check_eligibility(25, 1))
print(check_eligibility(16, 2))


# ============================================================
# 24. FUNCTION WITH FOR LOOP
# ============================================================

print("\n24. Function with For Loop")

def display_numbers(n):
    for number in range(1, n + 1):
        print(number, end=" ")

    print()

display_numbers(5)

# Use for when iterating over an iterable.


# ============================================================
# 25. FUNCTION WITH WHILE LOOP
# ============================================================

print("\n25. Function with While Loop")

def countdown(number):
    while number > 0:
        print(number, end=" ")
        number -= 1

    print("Done")

countdown(5)

# while executes as long as its condition is True.
# Update the condition variable to avoid infinite loops.


# ============================================================
# 26. FUNCTION WITH LOOP AND CONDITION
# ============================================================

print("\n26. Loop with Condition")

def get_even_numbers(numbers):
    result = []

    for number in numbers:
        if number % 2 == 0:
            result.append(number)

    return result

print(get_even_numbers([1, 2, 3, 4, 5, 6]))

# Input -> Iterate -> Filter -> Store -> Return


# ============================================================
# 27. FUNCTION WITH NESTED LOOPS
# ============================================================

print("\n27. Nested Loops")

def multiplication_table(n):
    for i in range(1, n + 1):
        for j in range(1, 6):
            print(f"{i} x {j} = {i * j}")

multiplication_table(2)

# The inner loop completes for each outer iteration.


# ============================================================
# 28. FUNCTION WITH LIST
# ============================================================

print("\n28. List Processing")

def calculate_average(numbers):
    if not numbers:
        return None

    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)

print(calculate_average([10, 20, 30, 40]))
print(calculate_average([]))

# Handle empty input to avoid division by zero.


# ============================================================
# 29. FUNCTION WITH TUPLE
# ============================================================

print("\n29. Tuple Processing")

def get_statistics(numbers):
    if not numbers:
        return None

    return min(numbers), max(numbers), sum(numbers)

result = get_statistics((10, 50, 20, 40))

print("Statistics:", result)

# Tuples are immutable sequences.


# ============================================================
# 30. FUNCTION WITH SET
# ============================================================

print("\n30. Set Processing")

def common_skills(candidate_skills, required_skills):
    return candidate_skills & required_skills

candidate = {"Python", "SQL", "RAG", "Docker"}
required = {"Python", "RAG", "AWS"}

print(sorted(common_skills(candidate, required)))

# & performs set intersection.
# Sets contain unique, hashable elements.


# ============================================================
# 31. FUNCTION WITH DICTIONARY
# ============================================================

print("\n31. Dictionary Processing")

def word_frequency(sentence):
    frequency = {}

    for word in sentence.lower().split():
        frequency[word] = frequency.get(word, 0) + 1

    return frequency

print(word_frequency("Python SQL Python RAG SQL Python"))

# Workflow:
# Split -> Iterate -> Count -> Store -> Return


# ============================================================
# 32. FUNCTION WITH STRING
# ============================================================

print("\n32. String Processing")

def reverse_string(text):
    return text[::-1]

print(reverse_string("Python"))
print(reverse_string("Harish"))

# [::-1] creates a reversed sequence.


# ============================================================
# 33. EARLY RETURN
# ============================================================

print("\n33. Early Return")

def safe_divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b

print(safe_divide(20, 5))
print(safe_divide(20, 0))

# return immediately exits the function.
# Early returns simplify validation.


# ============================================================
# 34. LOCAL VARIABLE
# ============================================================

print("\n34. Local Variable")

def local_example():
    message = "Inside Function"
    print(message)

local_example()

# message belongs to the local function scope.
# Accessing it outside the function raises NameError.


# ============================================================
# 35. GLOBAL VARIABLE
# ============================================================

print("\n35. Global Variable")

language = "Python"

def show_language():
    print("Inside:", language)

show_language()
print("Outside:", language)

# Functions can read global variables without global.


# ============================================================
# 36. GLOBAL KEYWORD
# ============================================================

print("\n36. Global Keyword")

counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
increment()

print("Counter:", counter)

# global allows rebinding a module-level variable.
# Prefer parameters and return values when possible.


# ============================================================
# 37. NESTED FUNCTION
# ============================================================

print("\n37. Nested Function")

def outer():
    print("Outer Function")

    def inner():
        print("Inner Function")

    inner()

outer()

# A nested function is defined inside another function.


# ============================================================
# 38. NONLOCAL KEYWORD
# ============================================================

print("\n38. Nonlocal Keyword")

def outer_counter():
    count = 0

    def increment_inner():
        nonlocal count
        count += 1

    increment_inner()
    increment_inner()

    return count

print(outer_counter())

# nonlocal allows rebinding a variable in an enclosing
# function scope.
#
# LEGB scope resolution:
# L - Local
# E - Enclosing
# G - Global
# B - Built-in


# ============================================================
# 39. RECURSIVE FUNCTION
# ============================================================

print("\n39. Recursion")

def factorial(n):
    if n < 0:
        raise ValueError("Expected a non-negative integer")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print("Factorial:", factorial(5))

# Workflow:
# factorial(5)
# 5 * factorial(4)
# 5 * 4 * factorial(3)
# 5 * 4 * 3 * factorial(2)
# 5 * 4 * 3 * 2 * factorial(1)
# Result: 120
#
# Recursion requires:
# 1. Base case
# 2. Recursive case
# 3. Progress towards the base case


# ============================================================
# 40. RECURSION VS ITERATION
# ============================================================

print("\n40. Recursion vs Iteration")

def recursive_sum(n):
    if n <= 0:
        return 0

    return n + recursive_sum(n - 1)

def iterative_sum(n):
    total = 0

    for number in range(1, n + 1):
        total += number

    return total

print("Recursive:", recursive_sum(5))
print("Iterative:", iterative_sum(5))

# Recursion uses function calls.
# Iteration uses loops.
# Both have O(n) time complexity here.
# Recursion uses O(n) call stack space.
# Iteration uses O(1) auxiliary space.


# ============================================================
# 41. LAMBDA FUNCTION
# ============================================================

print("\n41. Lambda Function")

square = lambda x: x ** 2

print(square(5))
print(square(10))

# Syntax:
# lambda parameters: expression
#
# Lambda is an anonymous function expression.
# It supports a single expression.
# The expression result is returned automatically.


# ============================================================
# 42. LAMBDA WITH MULTIPLE PARAMETERS AND CONDITIONS
# ============================================================

print("\n42. Lambda Expressions")

add_values = lambda a, b: a + b

maximum = lambda a, b: a if a > b else b

print(add_values(10, 20))
print(maximum(50, 30))

# Use def for complex or reusable named functions.
# Lambda is useful for short inline operations.


# ============================================================
# 43. HIGHER-ORDER FUNCTION
# ============================================================

print("\n43. Higher-Order Function")

def double(number):
    return number * 2

def apply_operation(operation, value):
    return operation(value)

print(apply_operation(double, 10))
print(apply_operation(lambda x: x ** 2, 5))

# Functions are first-class objects in Python.
# They can be assigned, passed and returned.
# A higher-order function accepts or returns a function.


# ============================================================
# 44. MAP FUNCTION
# ============================================================

print("\n44. Map")

numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x ** 2, numbers))

print("Original:", numbers)
print("Squared:", squared)

# Syntax:
# map(function, iterable)
#
# Applies a function to each item.
# Returns a lazy iterator in Python 3.


# ============================================================
# 45. FILTER FUNCTION
# ============================================================

print("\n45. Filter")

numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

print("Original:", numbers)
print("Filtered:", even)

# Syntax:
# filter(function, iterable)
#
# Keeps items for which the function returns a truthy value.
# Returns a lazy iterator.


# ============================================================
# 46. REDUCE FUNCTION
# ============================================================

print("\n46. Reduce")

from functools import reduce

numbers = [1, 2, 3, 4, 5]

total = reduce(lambda a, b: a + b, numbers, 0)

product = reduce(lambda a, b: a * b, numbers, 1)

print("Total:", total)
print("Product:", product)

# Syntax:
# reduce(function, iterable, initializer)
#
# Combines items into a single accumulated result.
#
# MAP    -> Transform
# FILTER -> Select
# REDUCE -> Aggregate


# ============================================================
# 47. DOCSTRINGS AND TYPE HINTS
# ============================================================

print("\n47. Docstrings and Type Hints")

def calculate_salary(
    monthly_salary: float,
    months: int = 12
) -> float:
    """Calculate total salary for the given number of months."""
    return monthly_salary * months

print(calculate_salary(50000))
print("Documentation:", calculate_salary.__doc__)
print("Annotations:", calculate_salary.__annotations__)

# Docstrings document the purpose of a function.
# Type hints describe expected input and output types.
# Python does not enforce ordinary type hints at runtime.


# ============================================================
# 48. MUTABLE ARGUMENTS AND DEFAULT VALUES
# ============================================================

print("\n48. Mutable Arguments and Defaults")

def modify_list(items):
    items.append("Python")
    return items

skills = ["SQL"]

print("Before:", skills)
print("Returned:", modify_list(skills))
print("After:", skills)

# Python passes arguments by object sharing.
# Mutating a shared mutable object can affect the caller.


# Incorrect pattern:
# def add_skill(skill, skills=[]):
#     skills.append(skill)
#     return skills
#
# Default values are evaluated when the function is defined.
# A mutable default can be shared across multiple calls.


def add_skill(skill, skills=None):
    if skills is None:
        skills = []

    skills.append(skill)
    return skills

print(add_skill("Python"))
print(add_skill("RAG"))

# None is a safe default for creating a fresh list per call.


# ============================================================
# 49. GENERATOR FUNCTION
# ============================================================

print("\n49. Generator Function")

def generate_numbers(n):
    for number in range(1, n + 1):
        yield number

generator = generate_numbers(5)

print("Type:", type(generator))
print("First:", next(generator))
print("Second:", next(generator))
print("Remaining:", list(generator))

# yield produces a value and suspends execution.
# The next iteration resumes from the suspended position.
# Generators produce values lazily.
# Useful for streaming and large datasets.


# ============================================================
# 50. FUNCTION WITH EXCEPTION HANDLING
# ============================================================

print("\n50. Exception Handling")

def divide_numbers(a, b):
    try:
        result = a / b

    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

    except TypeError:
        return "Error: Invalid data type"

    else:
        return result

    finally:
        print("Execution completed")

print(divide_numbers(20, 5))
print(divide_numbers(20, 0))
print(divide_numbers("Python", 5))

# try     -> Execute potentially failing code.
# except  -> Handle matching exceptions.
# else    -> Execute when no exception occurs.
# finally -> Execute during normal or exceptional exit.


# ============================================================
# FUNCTION FOUNDATION - KEY POINTS
# ============================================================
#
# 01. Definition and function call are different.
# 02. Parameters are names; arguments are supplied values.
# 03. print displays; return transfers a result.
# 04. Multiple returned values are packed into a tuple.
# 05. Functions without return implicitly return None.
# 06. *args collects additional positional arguments.
# 07. **kwargs collects additional keyword arguments.
# 08. / defines positional-only parameters.
# 09. * introduces keyword-only parameters.
# 10. Python follows LEGB scope resolution.
# 11. global rebinds module-level variables.
# 12. nonlocal rebinds enclosing function variables.
# 13. Recursion requires a terminating base case.
# 14. Lambda contains a single expression.
# 15. Functions are first-class objects.
# 16. map transforms, filter selects, reduce aggregates.
# 17. Type hints do not enforce runtime types.
# 18. Avoid mutable default arguments.
# 19. yield suspends execution and produces a value.
# 20. Handle edge cases and expected exceptions.
#
# ============================================================
# END OF PYTHON FUNCTIONS - 50 FOUNDATION EXAMPLES
# ============================================================