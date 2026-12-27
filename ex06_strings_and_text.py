## Exercise 06 - Strings and Text


# Build a string from the value stored in types_of_people.
types_of_people = 10
x = f"There are {types_of_people} types of people."

# These variables hold pieces of text used to build the next sentence.
binary = "binary"
do_not = "don't"
y = f"Those who know {binary} and those who {do_not}."

# Print the completed strings, not the individual parts.
print(x)
print(y)

# An f-string can also contain another string variable.
print(f"I said: {x}")
print(f"I also said: '{y}'")

# False is a Boolean value, not the string 'False'.
hilarious = False
joke_evaluation = "Isn't that joke so funny?! {}"

# .format() replaces the empty curly braces with the supplied value.
print(joke_evaluation.format(hilarious))

# The + operator joins two strings without adding a space.
w = "This is the left side of..."
e = "a string with a right side."

print(w + e)
