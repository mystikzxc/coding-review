'''
2. First duplicate repetition
'''

def first_duplicate(letters):
    seen = []

    for letter in letters:
        if letter in seen:
            return letter
        else:
            seen.append(letter)

    return None

print(first_duplicate(["python", "sql", "docker", "sql"]))