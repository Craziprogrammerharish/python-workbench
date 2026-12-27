## Exercise 18 - Names, Variables, Code, Functions


# this one is like your scripts with argv
# *args collects the arguments into a tuple.
def print_two(*args):
    # Unpack the tuple into two names; this expects exactly two arguments.
    arg1, arg2 = args
    print(f"arg1: {arg1}, arg2: {arg2}")

# ok, that *args is actually pointless, we can just do this
# Two named parameters are simpler when the function always takes two values.
def print_two_again(arg1, arg2):
    print(f"arg1: {arg1}, arg2: {arg2}")

# this just takes one argument
# This function has one parameter.
def print_one(arg1):
    print(f"arg1: {arg1}")

# this one takes no arguments
# This function takes no arguments.
def print_none():
    print("I got nothin'.")


# Call each function with the correct number of arguments to see its output.
print_two("Zed","Shaw")
print_two_again("Zed","Shaw")
print_one("First!")
print_none()
