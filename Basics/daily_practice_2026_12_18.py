# Daily Practice - 18 Dec 2026
# Topic: enumerate, zip and tuple unpacking

# 1. enumerate: index and value together
subjects = ["AI", "CN", "InfoSec", "Calculus"]
print("Subjects with numbers:")
for index, subject in enumerate(subjects, start=1):
    print(index, subject)

# 2. zip: two lists together
names = ["Ali", "Sara", "Bilal"]
marks = [88, 72, 91]
print("\nName and marks:")
for name, mark in zip(names, marks):
    print(name, "-", mark)

# 3. Tuple unpacking: swap two values
a, b = 10, 20
a, b = b, a
print("\nAfter swap: a =", a, ", b =", b)

# 4. Unpacking with star: first and rest
numbers = [5, 10, 15, 20, 25]
first, *rest = numbers
print("\nFirst:", first)
print("Rest:", rest)
print("Sum of rest:", sum(rest))

# 5. enumerate + zip combined: numbered result list
print("\nNumbered results:")
for i, (name, mark) in enumerate(zip(names, marks), start=1):
    status = "Pass" if mark >= 50 else "Fail"
    print(i, name, mark, status)
