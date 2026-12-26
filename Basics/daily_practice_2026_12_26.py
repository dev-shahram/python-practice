# Daily Practice - 26 Dec 2026
# Topic: dictionary basics (key-value pairs, get, update, loop)

# 1. A dictionary stores values against keys
student = {"name": "Shahram", "semester": 4, "cgpa": 3.0}
print("Name:", student["name"])
print("Semester:", student["semester"])

# 2. get() returns a default instead of an error for a missing key
print("City:", student.get("city", "not set"))

# 3. Add a new key and update an existing value
student["city"] = "Vehari"
student["cgpa"] = 3.2
print("Updated student:", student)

# 4. Loop over keys and values together
for key, value in student.items():
    print(key, "=", value)

# 5. Check if a key exists
print("cgpa in student:", "cgpa" in student)
print("marks in student:", "marks" in student)

# 6. Remove a key
removed = student.pop("city")
print("Removed city:", removed)
print("Final student:", student)
