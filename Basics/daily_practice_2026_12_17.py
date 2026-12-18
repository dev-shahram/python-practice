# Daily Practice - 17 Dec 2026
# Topic: Dictionary practice with .get() and dictionary comprehensions

# 1. Safe lookup with .get()
student = {"name": "Ali", "marks": 88, "city": "Vehari"}
print("Name:", student.get("name"))
print("Age:", student.get("age", "not given"))

# 2. Dictionary comprehension: square of each number
squares = {n: n * n for n in range(1, 6)}
print("Squares:", squares)

# 3. Dictionary comprehension with a condition: passed students
marks = {"Ali": 88, "Sara": 45, "Bilal": 72, "Zainab": 91}
passed = {name: m for name, m in marks.items() if m >= 50}
print("Passed:", passed)

# 4. Word lengths as a dictionary
words = ["python", "code", "daily"]
lengths = {word: len(word) for word in words}
print("Word lengths:", lengths)

# 5. Count letters in a word using a dictionary
word = "banana"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print("Letter counts:", counts)
