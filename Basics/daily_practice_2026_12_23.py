# Daily Practice - 23 Dec 2026
# Topic: list comprehensions basics


# 1. Build a list of squares in one line
squares = [number * number for number in range(1, 6)]
print("Squares:", squares)

# 2. Filter while building: keep only even numbers
evens = [number for number in range(1, 11) if number % 2 == 0]
print("Evens:", evens)

# 3. Transform strings: uppercase each subject name
subjects = ["calculus", "networks", "security"]
upper_subjects = [subject.upper() for subject in subjects]
print("Subjects:", upper_subjects)
