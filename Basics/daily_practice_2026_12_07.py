# Daily Python practice - 2026-12-07
# Simple practice: even/odd check and vowel count

def is_even(number):
    return number % 2 == 0

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

if __name__ == "__main__":
    print(is_even(7))   # False
    print(is_even(8))   # True
    print(count_vowels("Shahram"))  # 2
