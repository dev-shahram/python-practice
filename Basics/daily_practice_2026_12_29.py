# Daily Practice - 29 Dec 2026
# Topic: math module basics (sqrt, ceil, floor, factorial, pi)

import math

# 1. sqrt() gives the square root of a number
print("Square root of 81:", math.sqrt(81))

# 2. ceil() rounds up, floor() rounds down
print("Ceil of 4.2:", math.ceil(4.2))
print("Floor of 4.8:", math.floor(4.8))

# 3. factorial() multiplies all numbers from 1 to n
print("Factorial of 5:", math.factorial(5))

# 4. math.pi is the value of pi, useful for circle calculations
radius = 7
area = math.pi * radius * radius
print("Area of circle (r=7):", round(area, 2))

# 5. pow() raises a number to a power
print("2 to the power 10:", math.pow(2, 10))
