## Exercise 27 - Memorizing Logic
## Exercise 27 - Memorizing Logic

# NOT - Reverses the Boolean value.
print("NOT")
print(not False)  # True
print(not True)   # False


# OR - True when at least one condition is True.
print("\nOR")
print(True or False)   # True
print(True or True)    # True
print(False or True)   # True
print(False or False)  # False


# AND - True only when both conditions are True.
print("\nAND")
print(True and False)   # False
print(True and True)    # True
print(False and True)   # False
print(False and False)  # False


# NOT OR - Reverses the result of OR.
print("\nNOT OR")
print(not (True or False))   # False
print(not (True or True))    # False
print(not (False or True))   # False
print(not (False or False))  # True


# NOT AND - Reverses the result of AND.
print("\nNOT AND")
print(not (True and False))   # True
print(not (True and True))    # False
print(not (False and True))   # True
print(not (False and False))  # True


# NOT EQUAL - Checks whether values are different.
print("\nNOT EQUAL")
print(1 != 0)  # True
print(1 != 1)  # False
print(0 != 1)  # True
print(0 != 0)  # False


# EQUAL - Checks whether values are equal.
print("\nEQUAL")
print(1 == 0)  # False
print(1 == 1)  # True
print(0 == 1)  # False
print(0 == 0)  # True

# The book gives truth tables, not a standalone script.
# These are the table expressions and their expected results.
# Try them one at a time in the Python shell.

# not reverses a Boolean value.
# not False -> True
# not True -> False

# or is True when at least one side is True.
# True or False -> True
# True or True -> True
# False or True -> True
# False or False -> False

# and is True only when both sides are True.
# True and False -> False
# True and True -> True
# False and True -> False
# False and False -> False

# not reverses the or result.
# not (True or False) -> False
# not (True or True) -> False
# not (False or True) -> False
# not (False or False) -> True

# not reverses the and result.
# not (True and False) -> True
# not (True and True) -> False
# not (False and True) -> True
# not (False and False) -> True

# != checks whether the two values are different.
# 1 != 0 -> True
# 1 != 1 -> False
# 0 != 1 -> True
# 0 != 0 -> False

# == checks whether the two values are equal.
# 1 == 0 -> False
# 1 == 1 -> True
# 0 == 1 -> False
# 0 == 0 -> True

# >= means greater than or equal to; <= means less than or equal to.
