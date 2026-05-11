'''
Problem 2: Count each vowel

Now update it so it counts each vowel separately.
'''

def count_vowels(text):
    counts = {
        "a": 0,
        "e": 0,
        "i": 0,
        "o": 0,
        "u": 0
        }

    for char in text.lower():
        if char in counts:
                counts[char] += 1

    return counts

print(count_vowels("Vanguard Australia"))