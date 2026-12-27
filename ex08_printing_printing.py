## Exercise 08 - Printing, Printing


# Keep four placeholders in one reusable format string.
formatter = "{} {} {} {}"

# The four arguments fill the placeholders from left to right.
print(formatter.format(1, 2, 3, 4))
# The same formatter also works with text.
print(formatter.format("one", "two", "three", "four"))
# Boolean values can be formatted just like numbers and strings.
print(formatter.format(True, False, False, True))
# Passing the formatter itself shows that replacement text can contain braces.
print(formatter.format(formatter, formatter, formatter, formatter))
# Parentheses let me split a long function call across several lines.
print(formatter.format(
    "Try your",
    "Own text here",
    "Maybe a poem",
    "Or a song about fear"
))
