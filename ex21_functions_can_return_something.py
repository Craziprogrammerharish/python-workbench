## Exercise 21 - Functions Can Return Something
# Return passes the computed result back to whoever called the function.
def add(a, b):
    print(f"ADDING {a} + {b}")
    return a + b

# Subtract b from a and return the result.
def subtract(a, b):
    print(f"SUBTRACTING {a} - {b}")
    return a - b

# Multiply the two numbers and return the product.
def multiply(a, b):
    print(f"MULTIPLYING {a} * {b}")
    return a * b

# Division with / gives a float in Python 3.
def divide(a, b):
    print(f"DIVIDING {a} / {b}")
    return a / b


print("Let's do some math with just functions!")

# Each returned value is stored in a variable for later use.
age = add(30, 5)
height = subtract(78, 4)
weight = multiply(90, 2)
iq = divide(100, 2)

# Print all four computed values together.
print(f"Age: {age}, Height: {height}, Weight: {weight}, IQ: {iq}")


# A puzzle for the extra credit, type it in anyway.
print("Here is a puzzle.")

# The innermost function runs first: divide, multiply, subtract, then add.
what = add(age, subtract(height, multiply(weight, divide(iq, 2))))

# Display the final result of the nested calculation.
print("That becomes: ", what, "Can you do it by hand?")
