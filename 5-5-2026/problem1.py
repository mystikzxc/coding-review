'''
Problem 1: Count vowels

Write a function that counts how many vowels are in a word or sentence.
'''

def count_vowels(text):
    vowels = "aeiou"
    total = 0

    for i in text:
        for l in vowels:
            if i.lower() == l:
                total += 1
    return total

print(count_vowels("Vanguard Australia"))