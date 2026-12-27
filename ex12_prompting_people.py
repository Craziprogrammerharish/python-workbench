## Exercise 12 - Prompting People


# The message can go straight inside input() instead of using a separate print().
age = input("How old are you? ")
# Each input() returns a string, even if I type digits.
height = input("How tall are you? ")
weight = input("How much do you weigh? ")

# Use the saved answers in the final formatted message.
print(f"So, you're {age} old, {height} tall and {weight} heavy.")
