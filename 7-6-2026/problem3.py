'''
Problem 3: Debug this code

This code is supposed to return only words longer than 5 letters, but it has bugs.
'''

def long_words(words):
    result = []

    for word in words:
        if len(word) > 5:
            result.append(word)

    return result


print(long_words(["data", "automation", "cloud", "software", "AI"]))