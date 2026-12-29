## Exercise 33 - While Loops


i = 0
numbers = []

# Repeat while i is less than 6.
while i < 6:
    print(f"At the top i is {i}")
    numbers.append(i)

    # Increase i so the loop can eventually stop.
    i = i + 1
    print("Numbers now: ", numbers)
    print(f"At the bottom i is {i}")


print("The numbers: ")

# Print each stored number.
for num in numbers:
    print(num)
