## Exercise 26 - Congratulations, Take a Test!

# Fixed: argv must be imported before using it.
from sys import argv

# Asking questions

print("How old are you?", end=' ')
age = input()

print("How tall are you?", end=' ')
height = input()  # Fixed: missing height input.

print("How much do you weigh?", end=' ')  # Fixed: missing parenthesis.
weight = input()

print(f"So, you're {age} old, {height} tall and {weight} heavy.")


# Reading files

script, filename = argv

txt = open(filename)  # Fixed: incorrect variable name.

print(f"Here's your file {filename}:")  # Fixed: missing f-string.
print(txt.read())  # Fixed: incorrect variable name.

print("Type the filename again:")
file_again = input("> ")

txt_again = open(file_again)

print(txt_again.read())  # Fixed: incorrect method call.


# Strings and escape sequences

print("Let's practice everything.")  # Fixed: quotation marks.

# Fixed: unterminated multiline string.
print('You\'d need to know \'bout escapes with \\ that do \n newlines and \t tabs.')

poem = """
\tThe lovely world
with logic so firmly planted
cannot discern \n the needs of love
nor comprehend passion from intuition
and requires an explanation
\n\t\twhere there is none.
"""

print("--------------")  # Fixed: missing quotation mark.
print(poem)
print("--------------")  # Fixed: missing opening quotation mark.


# Arithmetic operations

five = 10 - 2 + 3 - 6  # Fixed: missing operand.
print(f"This should be five: {five}")  # Fixed: missing parenthesis.


# Functions and return values

def secret_formula(started):  # Fixed: missing colon.
    jelly_beans = started * 500
    jars = jelly_beans / 1000
    crates = jars / 100  # Fixed: missing division operator.
    return jelly_beans, jars, crates


start_point = 10000

# Fixed: unpack all three returned values.
beans, jars, crates = secret_formula(start_point)

# String formatting using format().
print("With a starting point of: {}".format(start_point))

# String formatting using f-string.
print(f"We'd have {beans} beans, {jars} jars, and {crates} crates.")

start_point = start_point / 10

print("We can also do that this way:")

formula = secret_formula(start_point)  # Fixed: incorrect variable name.

# Unpack the returned tuple into format().
print("We'd have {} beans, {} jars, and {} crates.".format(*formula))


# Conditional statements

people = 20
cats = 30  # Fixed: incorrect variable name.
dogs = 15


if people < cats:
    print("Too many cats! The world is doomed!")  # Fixed: Python 3 syntax.

if people > cats:  # Fixed: incorrect comparison operator.
    print("Not many cats! The world is saved!")

if people < dogs:
    print("The world is drooled on!")

if people > dogs:  # Fixed: missing colon.
    print("The world is dry!")


dogs += 5

if people >= dogs:
    print("People are greater than or equal to dogs.")

if people <= dogs:  # Fixed: missing colon.
    print("People are less than or equal to dogs.")  # Fixed: missing quote.


if people == dogs:
    print("People are dogs.")