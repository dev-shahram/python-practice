# Daily practice - 11 Dec 2026
# Topic: dictionary basics

student = {
    "name": "Shahram",
    "semester": 4,
    "marks": 75,
}

# Access values
print("Name:", student["name"])
print("Semester:", student["semester"])

# Add and update values
student["city"] = "Vehari"
student["marks"] = 80
print("Updated student:", student)

# Check if a key exists
if "city" in student:
    print("City key exists")

# Loop through keys and values
for key, value in student.items():
    print(key, "=", value)

# Count word frequency using a dictionary
words = ["python", "ai", "python", "networks", "ai", "python"]
frequency = {}
for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:", frequency)
