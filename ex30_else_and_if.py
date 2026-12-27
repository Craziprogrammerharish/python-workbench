## Exercise 30 - Else and If


# Start with the given counts for people, cars and trucks.
people = 30
cars = 40
trucks = 15


# Only one branch in this if/elif/else chain runs.
if cars > people:
    print("We should take the cars.")
# elif is checked only if the previous if condition was False.
elif cars < people:
    print("We should not take the cars.")
# else handles the remaining case when neither comparison is True.
else:
    print("We can't decide.")

# Start a new decision chain to compare the number of trucks and cars.
if trucks > cars:
    print("That's too many trucks.")
# This branch runs if trucks are fewer than cars.
elif trucks < cars:
    print("Maybe we could take the trucks.")
# If the counts are equal, fall back to else.
else:
    print("We still can't decide.")

# The last decision compares people with trucks.
if people > trucks:
    print("Alright, let's just take the trucks.")
# This runs only if people are not greater than trucks.
else:
    print("Fine, let's stay home then.")
