# Daily Practice - 22 Dec 2026
# Topic: exception handling basics (try, except, else, finally)


# 1. Division that can fail: ZeroDivisionError is caught, program continues
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Cannot divide by zero."
    else:
        return result
    finally:
        print("safe_divide finished for", a, "and", b)


print(safe_divide(10, 2))
print(safe_divide(10, 0))


# 2. Converting text to a number: ValueError is caught
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return None


print("\nNumber from '42':", to_number("42"))
print("Number from 'abc':", to_number("abc"))


# 3. Reading a list item safely: IndexError is caught
marks = [18, 22, 15, 24]

for index in [1, 10]:
    try:
        print("\nMark at index", index, "is", marks[index])
    except IndexError:
        print("\nIndex", index, "is out of range.")


# 4. Raising our own error when input is not valid
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return "Age is valid."


try:
    print("\n" + check_age(-5))
except ValueError as error:
    print("\nError:", error)
