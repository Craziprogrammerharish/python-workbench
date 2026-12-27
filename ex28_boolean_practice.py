## Exercise 28 - Boolean Practice

# 01. Both conditions are True.
print(True and True)  # True

# 02. One condition is False.
print(False and True)  # False

# 03. The second comparison is False.
print(1 == 1 and 2 == 1)  # False

# 04. Both strings are equal.
print("test" == "test")  # True

# 05. At least one condition is True.
print(1 == 1 or 2 != 1)  # True

# 06. Both conditions are True.
print(True and 1 == 1)  # True

# 07. The first condition is False.
print(False and 0 != 0)  # False

# 08. The first condition is True.
print(True or 1 == 1)  # True

# 09. The strings are different.
print("test" == "testing")  # False

# 10. The second comparison is False.
print(1 != 0 and 2 == 1)  # False

# 11. Checks whether the strings are different.
print("test" != "testing")  # True

# 12. A string and an integer are not equal here.
print("test" == 1)  # False

# 13. NOT reverses False into True.
print(not (True and False))  # True

# 14. NOT reverses True into False.
print(not (1 == 1 and 0 != 1))  # False

# 15. OR returns True, then NOT reverses it.
print(not (10 == 1 or 1000 == 1000))  # False

# 16. The inner OR is True, so NOT returns False.
print(not (1 != 10 or 3 == 4))  # False

# 17. The inner AND is False, so NOT returns True.
print(not ("testing" == "testing" and "Zed" == "Cool Guy"))  # True

# 18. The two inner comparisons are False, so NOT returns True.
print(1 == 1 and (not ("testing" == 1 or 1 == 0)))  # True

# 19. The first condition is False, so AND returns False.
print("chunky" == "bacon" and (not (3 == 4 or 3 == 3)))  # False

# 20. The inner OR is True, which NOT reverses to False.
print(3 == 3 and (not ("testing" == "testing" or "Python" == "Fun")))  # False


# Additional example from the book.
print(3 != 4 and not ("testing" != "test" or "Python" == "Python"))
# False