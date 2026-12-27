## Exercise 24 - More Practice


# Quick revision of printing and string escape sequences.
print("Let's practice everything.")
# Backslashes keep the single quote and literal backslash inside this string.
print('You\'d need to know \'bout escapes with \\ that do:')
print('\n newlines and \t tabs.')

# Triple quotes preserve line breaks; escape sequences add tabs and newlines.
poem = """
\tThe lovely world
with logic so firmly planted
cannot discern \n the needs of love
nor comprehend passion from intuition
and requires an explanation
\n\t\twhere there is none.
"""

# Print separators around the multi-line string.
print("--------------")
print(poem)
print("--------------")


# Compute an arithmetic expression using left-to-right addition and subtraction.
five = 10 - 2 + 3 - 6
print(f"This should be five: {five}")

# The function calculates three related quantities from the starting value.
def secret_formula(started):
    # Calculate beans first, then convert them into jars and crates.
    jelly_beans = started * 500
    jars = jelly_beans / 1000
    crates = jars / 100
    # Returning three values packs them into a tuple.
    return jelly_beans, jars, crates


# Set the input value and unpack the returned tuple into three variables.
start_point = 10000
beans, jars, crates = secret_formula(start_point)

# Compare .format() with the f-string version.
# remember that this is another way to format a string
print("With a starting point of: {}".format(start_point))
# it's just like with an f"" string
print(f"We'd have {beans} beans, {jars} jars, and {crates} crates.")

# Reduce the starting value to one tenth.
start_point = start_point / 10

print("We can also do that this way:")
# Store the whole returned tuple this time instead of unpacking it immediately.
formula = secret_formula(start_point)
# this is an easy way to apply a list to a format string
# *formula unpacks the three tuple values as arguments to .format().
print("We'd have {} beans, {} jars, and {} crates.".format(*formula))
