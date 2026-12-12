"""Daily Python practice - 12 Dec 2026
Topic: Sets and tuples basics
- create a set (duplicates are removed automatically)
- add and remove items in a set
- check if an item is in a set
- common items between two sets (intersection)
- create a tuple and read items by index
"""

# Create a set of subjects (notice the duplicate "AI")
subjects = {"AI", "Networks", "Calculus", "AI", "Security"}
print("Subjects set:", subjects)

# Add a new subject
subjects.add("Ideology")
print("After add:", subjects)

# Remove a subject
subjects.remove("Ideology")
print("After remove:", subjects)

# Check if a subject is in the set
if "AI" in subjects:
    print("AI is in the set")

# Find subjects common in two sets
semester_subjects = {"AI", "Networks", "Databases"}
common = subjects.intersection(semester_subjects)
print("Common subjects:", common)

# Create a tuple (a tuple cannot be changed after creation)
student_info = ("Shahram", 4, "SP25-BCS-025")
print("Student tuple:", student_info)

# Read tuple items by index
print("Name:", student_info[0])
print("Semester:", student_info[1])
print("Registration:", student_info[2])

# Loop through the tuple
for item in student_info:
    print(item)
