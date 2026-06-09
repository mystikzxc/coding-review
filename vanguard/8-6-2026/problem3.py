'''
Problem 3, anagram

Write a function that checks whether two words are anagrams.
'''

def is_anagram(word1, word2):
    if sorted(word1) == sorted(word2):
        return True
    else:
        return False

print(is_anagram("listen", "silent"))