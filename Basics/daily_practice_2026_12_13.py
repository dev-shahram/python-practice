# Daily practice - 13 Dec 2026
# Topic: functions basics


# A function takes input, does work, and returns a result
def greet(name):
    return "Hello, " + name


# Function with two parameters
def add(a, b):
    return a + b


# Function with a condition inside
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False


# Function that works on a list
def count_passed(marks_list):
    passed = 0
    for marks in marks_list:
        if marks >= 50:
            passed += 1
    return passed


# Function with a default value
def power(base, exponent=2):
    return base ** exponent


print(greet("Shahram"))
print("Add:", add(10, 5))
print("Is 7 even:", is_even(7))
print("Is 8 even:", is_even(8))

marks = [45, 60, 75, 30, 90]
print("Passed students:", count_passed(marks))

print("5 squared:", power(5))
print("2 to the power 3:", power(2, 3))
