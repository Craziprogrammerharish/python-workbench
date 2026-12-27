## Exercise 05 - More Variables and Printing


# Keep the person's details in variables so they can be reused.
my_name = 'Zed A. Shaw'
# The number values are integers; the text values are strings.
my_age = 35 # not a lie
my_height = 74 # inches
my_weight = 180 # lbs
my_eyes = 'Blue'
my_teeth = 'White'
my_hair = 'Brown'

# An f-string puts the variable's value wherever I use curly braces.
print(f"Let's talk about {my_name}.")
print(f"He's {my_height} inches tall.")
print(f"He's {my_weight} pounds heavy.")
print("Actually that's not too heavy.")
# More than one variable can be used in a single f-string.
print(f"He's got {my_eyes} eyes and {my_hair} hair.")
print(f"His teeth are usually {my_teeth} depending on the coffee.")

# this line is tricky, try to get it exactly right
# Add the three numeric values first and then display the answer.
total = my_age + my_height + my_weight
print(f"If I add {my_age}, {my_height}, and {my_weight} I get {total}.")
