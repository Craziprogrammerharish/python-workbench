## Exercise 11 - Asking Questions


# end=' ' keeps the cursor on the same line for the answer.
print("How old are you?", end=' ')
# input() waits for the user and stores what they type as a string.
age = input()
# Ask the remaining questions and read each answer in the same way.
print("How tall are you?", end=' ')
height = input()
print("How much do you weigh?", end=' ')
weight = input()

# Put all three answers into a single sentence using an f-string.
print(f"So, you're {age} old, {height} tall and {weight} heavy.")
