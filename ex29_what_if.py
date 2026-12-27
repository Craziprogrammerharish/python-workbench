## Exercise 29 - What If


# Assign the initial number of people, cats and dogs.
people = 20
cats = 30
dogs = 15


# Run this block only when the comparison is True.
if people < cats:
    print("Too many cats! The world is doomed!")

# This is a separate if statement, not part of the previous condition.
if people > cats:
    print("Not many cats! The world is saved!")

# Check whether people are fewer than dogs.
if people < dogs:
    print("The world is drooled on!")

# Check the opposite comparison independently.
if people > dogs:
    print("The world is dry!")


# Add 5 to dogs. This is the same as dogs = dogs + 5.
dogs += 5

# These next checks both run because people and dogs are now equal.
if people >= dogs:
    print("People are greater than or equal to dogs.")

# Less than or equal is also True when both values are equal.
if people <= dogs:
    print("People are less than or equal to dogs.")


# == compares two values; = would assign a value instead.
if people == dogs:
    print("People are dogs.")
