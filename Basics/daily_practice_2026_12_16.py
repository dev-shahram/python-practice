# Daily practice - 16 Dec 2026
# Topic: list comprehensions (a short way to build a list with a loop)


# A list comprehension builds a list in one line.
# [expression for item in sequence] runs the loop and collects results.
def squares(numbers):
    return [number * number for number in numbers]


# A comprehension can also filter items with an if condition.
# Only items where the condition is True are kept.
def passed_marks(marks):
    return [mark for mark in marks if mark >= 50]


# The expression can call a function on each item.
# Here len() gives the length of each word.
def word_lengths(words):
    return [len(word) for word in words]


# Strings can be changed inside a comprehension too.
# .upper() makes every letter capital.
def shout_names(names):
    return [name.upper() for name in names]


# enumerate() gives (index, value) pairs.
# The comprehension turns each pair into a sentence.
def numbered_list(items):
    return [f"{index + 1}. {item}" for index, item in enumerate(items)]


print("Squares of 1 to 5:", squares([1, 2, 3, 4, 5]))

marks = [55, 72, 88, 40, 91]
print("Passed marks:", passed_marks(marks))

print("Word lengths:", word_lengths(["python", "code", "loop"]))

print("Names in capitals:", shout_names(["Ali", "Sara", "Bilal"]))

print("Numbered list:")
for line in numbered_list(["wake up", "study", "sleep"]):
    print(line)
