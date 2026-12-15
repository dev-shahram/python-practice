# Daily practice - 15 Dec 2026
# Topic: loops practice (for and while, using functions from 13 Dec practice)


# A for loop repeats for every item in a sequence.
# range(1, 11) gives numbers from 1 to 10.
def multiplication_table(number):
    lines = []
    for i in range(1, 11):
        lines.append(f"{number} x {i} = {number * i}")
    return lines


# A while loop repeats until its condition becomes False.
# Here we keep dividing by 10 until no digits are left.
def sum_of_digits(number):
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


# Nested loops: the inner loop finishes fully for each outer step.
# This prints a triangle pattern of stars.
def star_pattern(rows):
    lines = []
    for row in range(1, rows + 1):
        line = ""
        for _ in range(row):
            line += "*"
        lines.append(line)
    return lines


# Loop with a flag: stop early with break when the target is found.
def find_number(numbers, target):
    found = False
    position = -1
    for index, value in enumerate(numbers):
        if value == target:
            found = True
            position = index
            break
    return found, position


print("Table of 7:")
for line in multiplication_table(7):
    print(line)

print("Sum of digits of 2026:", sum_of_digits(2026))

print("Star pattern:")
for line in star_pattern(4):
    print(line)

marks = [55, 72, 88, 40, 91]
print("Find 88 in marks:", find_number(marks, 88))
print("Find 100 in marks:", find_number(marks, 100))
