# Daily Practice - 27 Dec 2026
# Topic: set basics (unique values, add, remove, union, intersection)

# 1. A set stores unique values only, duplicates are removed
subjects = {"CN", "InfoSec", "AI", "CN", "Calculus"}
print("Subjects:", subjects)
print("Total subjects:", len(subjects))

# 2. Add and remove values
subjects.add("Ideology")
subjects.remove("AI")
print("After add/remove:", subjects)

# 3. Check if a value exists
print("CN in subjects:", "CN" in subjects)
print("AI in subjects:", "AI" in subjects)

# 4. Union: all values from both sets
friends_subjects = {"CN", "DBMS", "AI"}
print("Union:", subjects | friends_subjects)

# 5. Intersection: values common to both sets
print("Common:", subjects & friends_subjects)

# 6. Difference: values in first set but not in second
print("Only mine:", subjects - friends_subjects)

# 7. Convert a list with duplicates into a set of unique values
marks = [15, 17, 15, 20, 17, 19]
print("Unique marks:", set(marks))
