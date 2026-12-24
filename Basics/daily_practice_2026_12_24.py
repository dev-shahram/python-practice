# Daily Practice - 24 Dec 2026
# Topic: set basics (unique values, union, intersection, difference)

# 1. A set keeps only unique values
marks = [80, 75, 80, 90, 75, 85]
unique_marks = set(marks)
print("Unique marks:", sorted(unique_marks))

# 2. Add and remove values
subjects = {"AI", "CN", "InfoSec"}
subjects.add("Calculus")
subjects.discard("CN")  # discard does not error if value is missing
print("Subjects:", sorted(subjects))

# 3. Membership check with in
print("AI in subjects:", "AI" in subjects)
print("CN in subjects:", "CN" in subjects)

# 4. Union: values in either set
morning = {"AI", "CN", "Calculus"}
evening = {"Ideology", "CN", "InfoSec"}
print("Union:", sorted(morning | evening))

# 5. Intersection: values common to both sets
print("Intersection:", sorted(morning & evening))

# 6. Difference: values in first set but not second
print("Morning only:", sorted(morning - evening))
print("Evening only:", sorted(evening - morning))
