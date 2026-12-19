# Daily Practice - 19 Dec 2026
# Topic: functions practice - default parameters and multiple return values

# 1. Default parameter: value is used when no argument is given
def greet(name="Student"):
    return "Hello, " + name


print(greet("Shahram"))
print(greet())


# 2. Default parameter in a calculation
def calculate_bill(price, quantity=1):
    return price * quantity


print("\nBill for 3 items:", calculate_bill(500, 3))
print("Bill for 1 item:", calculate_bill(500))


# 3. Function returning multiple values (tuple unpacking)
def min_max(numbers):
    return min(numbers), max(numbers)


marks = [72, 88, 55, 91, 64]
lowest, highest = min_max(marks)
print("\nLowest:", lowest)
print("Highest:", highest)


# 4. Multiple returns: average and grade together
def result(marks_list):
    average = sum(marks_list) / len(marks_list)
    if average >= 80:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "F"
    return average, grade


avg, grade = result(marks)
print("\nAverage:", avg)
print("Grade:", grade)


# 5. Keyword arguments: pass values by name, order does not matter
def student_info(name, age, city):
    return name + ", " + str(age) + ", " + city


print()
print(student_info(city="Vehari", name="Ali", age=20))
