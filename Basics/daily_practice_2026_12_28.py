# Daily Practice - 28 Dec 2026
# Topic: tuple basics (immutable sequence, unpacking, count, index)

# 1. A tuple stores values in order, like a list, but it cannot be changed
subjects = ("Calculus", "Computer Networks", "Information Security", "AI")
print(subjects)
print("First subject:", subjects[0])
print("Last subject:", subjects[-1])

# 2. Length and slicing work the same as a list
print("Total subjects:", len(subjects))
print("First two:", subjects[:2])

# 3. Unpacking: give each value its own variable in one line
name, reg_no, section = ("Muhammad Shahram Abid", "SP25-BCS-025", "SP25-BCS-4A")
print(name, "|", reg_no, "|", section)

# 4. count() tells how many times a value appears
marks = (15, 17, 15, 20, 19)
print("15 appears:", marks.count(15), "times")

# 5. index() tells the position of the first match
print("20 is at index:", marks.index(20))

# 6. A tuple can hold mixed types, and membership check uses "in"
student = ("Shahram", 20, 3.00)
print("Shahram in student:", "Shahram" in student)

# 7. Tuples are immutable: this line would give an error, so it stays a comment
# subjects[0] = "Ideology"  # TypeError: 'tuple' object does not support item assignment
