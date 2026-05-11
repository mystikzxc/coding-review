'''
Problem 2: Count words

Write a function that counts how many times each word appears in a sentence.
'''

def count_words(sentence):
    sentence_dict = {}

    # convert string to list split by words
    sentence_list = sentence.lower().split()

    # convert words to dictionary
    for word in sentence_list:
        sentence_dict[word] = 0

    # add words
    for word in sentence_list:
        if word in sentence_list:
            sentence_dict[word] += 1


    return sentence_dict

print(count_words("data helps people and data helps business"))