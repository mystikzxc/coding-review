'''
Problem 2: Clean and count words

Write a function that counts words in a sentence, but ignores capital letters and simple punctuation.
'''

def count_clean_words(sentence):
    
    # initialise counts dictionary
    counts = {}

    sentence = sentence.lower() # make sentence lowercase
    sentence = sentence.replace(".", "") # remove full stops
    sentence = sentence.replace("!", "") # remove exclamation marks
    sentence = sentence.split() # add words to counts dictionary

    for word in sentence:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts

print(count_clean_words("Data helps people. Data helps business!"))