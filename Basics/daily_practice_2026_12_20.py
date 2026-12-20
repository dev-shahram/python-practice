# Daily Practice - 20 Dec 2026
# Topic: lambda functions and sorting with key

# 1. A lambda is a small one-line function
square = lambda x: x * x

print("Square of 6:", square(6))


# 2. Lambda with two inputs
add = lambda a, b: a + b

print("Sum:", add(15, 25))


# 3. Sort words by length using lambda as the key
words = ["python", "code", "computer", "ai"]
by_length = sorted(words, key=lambda word: len(word))

print("\nWords by length:", by_length)


# 4. Sort students by marks (highest first)
students = [("Ali", 72), ("Sara", 91), ("Bilal", 64), ("Zainab", 88)]
by_marks = sorted(students, key=lambda student: student[1], reverse=True)

print("\nStudents by marks:")
for name, marks in by_marks:
    print(name, "-", marks)


# 5. Sort dictionaries by a value
subjects = [
    {"name": "AI", "marks": 19},
    {"name": "CN", "marks": 17},
    {"name": "Ideology", "marks": 20},
]
ranked = sorted(subjects, key=lambda subject: subject["marks"], reverse=True)

print("\nSubjects ranked:")
for subject in ranked:
    print(subject["name"], "-", subject["marks"])
