# Daily Practice - 21 Dec 2026
# Topic: file handling basics (write, read, append)

# 1. Write text to a file ("w" creates the file or replaces its content)
with open("notes.txt", "w") as file:
    file.write("Python file handling\n")
    file.write("Mode w writes, mode r reads, mode a appends.\n")

print("File written.")


# 2. Read the whole file back ("r" is read mode)
with open("notes.txt", "r") as file:
    content = file.read()

print("\nFile content:")
print(content)


# 3. Append one more line ("a" adds at the end, old content stays)
with open("notes.txt", "a") as file:
    file.write("The with block closes the file automatically.\n")

print("Line appended.")


# 4. Read the file line by line and number each line
print("\nNumbered lines:")
with open("notes.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(number, "-", line.strip())


# 5. Count the words in the file
with open("notes.txt", "r") as file:
    words = file.read().split()

print("\nTotal words:", len(words))
