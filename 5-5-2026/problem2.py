'''
Problem 2: Count each vowel

Now update it so it counts each vowel separately.
'''

def count_vowels(text):
    vowels = {"a": 0,
              "e": 0,
              "i": 0,
              "o": 0,
              "u": 0}

    for i in text:
        for l in vowels:
            if i.lower() == l:
                vowels[l] += 1
    return vowels

print(count_vowels("Vanguard Australia"))