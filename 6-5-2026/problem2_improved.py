'''
Problem 2: Count words

Write a function that counts how many times each word appears in a sentence.
'''

def count_words(sentence):
    counts = {}

    # convert string to list split by words
    words = sentence.lower().split()

    # add words to counts
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts

print(count_words("data helps people and data helps business"))