## Exercise 14 - Prompting and Passing


# Terminal: python ex14_prompting_and_passing.py Harish

# Import argv so the user name can be passed from the terminal.
from sys import argv

# The first argument is the script name; the second is the user name.
script, user_name = argv
# Use the same short prompt for each question.
prompt = '> '

# Personalize the questions using the name passed in.
print(f"Hi {user_name}, I'm the {script} script.")
print("I'd like to ask you a few questions.")
print(f"Do you like me {user_name}?")
# Wait for the answer and keep it in likes.
likes = input(prompt)

print(f"Where do you live {user_name}?")
# Save the place entered by the user.
lives = input(prompt)

print("What kind of computer do you have?")
# Save the computer details in another variable.
computer = input(prompt)

# A triple-quoted f-string puts all the answers into a multi-line summary.
print(f"""
Alright, so you said {likes} about liking me.
You live in {lives}.  Not sure where that is.
And you have a {computer} computer.  Nice.
""")
