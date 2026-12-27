## Exercise 25 - Even More Practice


# This file defines functions; it is meant to be imported in the Python shell.

# split(' ') separates the string at spaces and returns a list of words.
def break_words(stuff):
    """This function will break up words for us."""
    words = stuff.split(' ')
    return words

# sorted() returns a new sorted list; it does not change the original.
def sort_words(words):
    """Sorts the words."""
    return sorted(words)

# pop(0) removes and returns the first item, so the original list changes.
def print_first_word(words):
    """Prints the first word after popping it off."""
    word = words.pop(0)
    print(word)

# Index -1 means the last item in the list.
def print_last_word(words):
    """Prints the last word after popping it off."""
    word = words.pop(-1)
    print(word)

# Combine the earlier functions to turn a sentence into sorted words.
def sort_sentence(sentence):
    """Takes in a full sentence and returns the sorted words."""
    words = break_words(sentence)
    return sort_words(words)

# Split the sentence into words and print its original first and last word.
def print_first_and_last(sentence):
    """Prints the first and last words of the sentence."""
    words = break_words(sentence)
    print_first_word(words)
    print_last_word(words)

# Sort the sentence first, then print and remove the first and last word.
def print_first_and_last_sorted(sentence):
    """Sorts the words then prints the first and last one."""
    words = sort_sentence(sentence)
    print_first_word(words)
    print_last_word(words)


## Python shell practice (book page 91)
# These are the original interactive exercises, shown as comments.
# In the Python shell, use this import first because the file has a descriptive name:
# import ex25_even_more_practice as ex25
# Then follow the remaining lines of the book's session one at a time.
# Original session:
# import ex25
# sentence = "All good things come to those who wait."
# words = ex25.break_words(sentence)
# words
# sorted_words = ex25.sort_words(words)
# sorted_words
# ex25.print_first_word(words)
# ex25.print_last_word(words)
# words
# ex25.print_first_word(sorted_words)
# ex25.print_last_word(sorted_words)
# sorted_words
# sorted_words = ex25.sort_sentence(sentence)
# sorted_words
# ex25.print_first_and_last(sentence)
# ex25.print_first_and_last_sorted(sentence)
