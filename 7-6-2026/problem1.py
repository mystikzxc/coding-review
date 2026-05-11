'''
Problem 1: Reverse a string

Write a function that reverses a word or sentence.
'''

def reverse_text(text):
    reverse = ""
    index = -1
    count = 0

    while count < len(text):
        reverse += text[index]
        index -= 1
        count += 1

    return reverse


print(reverse_text("Vanguard"))