# Daily Practice - 8 December 2026
# Topic: strings and numbers (basic level)
# Builds on 7 Dec: even/odd check and vowel count.

# 1. Reverse a string
def reverse_string(text):
    return text[::-1]


# 2. Count consonants in a sentence
# A consonant is a letter that is not a vowel (a, e, i, o, u).
def count_consonants(text):
    vowels = "aeiou"
    count = 0
    for ch in text.lower():
        if ch.isalpha() and ch not in vowels:
            count += 1
    return count


# 3. Sum of the digits of a number
# Example: 247 -> 2 + 4 + 7 = 13
def sum_of_digits(number):
    total = 0
    for digit in str(abs(number)):
        total += int(digit)
    return total


# 4. Find the largest number in a list
def largest_number(numbers):
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest


if __name__ == "__main__":
    print(reverse_string("shahram"))            # marhahs
    print(count_consonants("Hello World"))      # 7
    print(sum_of_digits(247))                  # 13
    print(largest_number([4, 9, 2, 15, 7]))    # 15
