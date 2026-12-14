# Daily practice - 14 Dec 2026
# Topic: string basics (using functions from 13 Dec practice)


# A string is text. Index starts from 0.
def first_and_last(text):
    return text[0], text[-1]


# Slicing takes a part of the string: text[start:end]
def first_three(text):
    return text[:3]


# Count vowels with a loop and a condition
def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


# split() breaks a sentence into words, join() joins them back
def word_count(sentence):
    words = sentence.split()
    return len(words)


def reverse_words(sentence):
    words = sentence.split()
    return " ".join(reversed(words))


name = "Shahram"
print("Name:", name)
print("First, last:", first_and_last(name))
print("First three letters:", first_three(name))
print("Upper:", name.upper())
print("Lower:", name.lower())
print("Vowels in name:", count_vowels(name))

sentence = "python is easy to learn"
print("Sentence:", sentence)
print("Word count:", word_count(sentence))
print("Reversed words:", reverse_words(sentence))
print("Replace:", sentence.replace("easy", "fun"))
