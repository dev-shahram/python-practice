# Daily Practice - 25 Dec 2026
# Topic: tuple basics (indexing, slicing, unpacking, count, index)

# 1. A tuple is ordered and cannot be changed after creation
subjects = ("Ideology", "Calculus", "AI", "CN", "InfoSec")
print("Subjects:", subjects)
print("First subject:", subjects[0])
print("Last subject:", subjects[-1])

# 2. Slicing gives a smaller tuple
print("First three:", subjects[:3])
print("Last two:", subjects[-2:])

# 3. Unpacking: one variable for each value
ideology, calculus, ai, cn, infosec = subjects
print("Unpacked:", ideology, calculus, ai, cn, infosec)

# 4. count() and index()
marks = (80, 75, 80, 90, 80)
print("80 appears:", marks.count(80), "times")
print("First 90 is at index:", marks.index(90))

# 5. Membership check with in
print("AI in subjects:", "AI" in subjects)
print("DSA in subjects:", "DSA" in subjects)
