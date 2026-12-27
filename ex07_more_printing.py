## Exercise 07 - More Printing


# Print a few strings normally, then use .format() to fill a placeholder.
print("Mary had a little lamb.")
print("Its fleece was white as {}.".format('snow'))
print("And everywhere that Mary went.")
# Multiplying a string by 10 repeats it ten times.
print("." * 10)  # what'd that do?

# Store one character in each variable to see how strings join together.
end1 = "C"
end2 = "h"
end3 = "e"
end4 = "e"
end5 = "s"
end6 = "e"
end7 = "B"
end8 = "u"
end9 = "r"
end10 = "g"
end11 = "e"
end12 = "r"

# end=' ' replaces the usual newline with a space.
# watch end = ' ' at the end. try removing it to see what happens
# Join the first six letters, then keep the next print on the same line.
print(end1 + end2 + end3 + end4 + end5 + end6, end=' ')
# Join the remaining letters to finish the output.
print(end7 + end8 + end9 + end10 + end11 + end12)
