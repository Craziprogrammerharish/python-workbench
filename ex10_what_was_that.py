## Exercise 10 - What Was That?


# \t adds a tab before the text.
tabby_cat = "\tI'm tabbed in."
# \n starts a new line inside the string.
persian_cat = "I'm split\non a line."
# Two backslashes in the source make one literal backslash in the output.
backslash_cat = "I'm \\ a \\ cat."

# Triple quotes let me keep a longer string on separate lines.
fat_cat = """
I'll do a list:
\t* Cat food
\t* Fishies
\t* Catnip\n\t* Grass
"""

# Print the strings to see how each escape sequence changes the output.
print(tabby_cat)
print(persian_cat)
print(backslash_cat)
print(fat_cat)
