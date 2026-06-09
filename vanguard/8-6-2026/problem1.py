'''
Problem 1, modulo

Print numbers from 1 to 20.

If divisible by 3, print "duck"
If divisible by 5, print "goose"
If divisible by both, print "duckgoose"
Otherwise, print the number
'''

def duck_goose(n):
    for number in range(1, n + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("duckgoose")
        elif number % 3 ==0:
            print("duck")
        elif number % 5 == 0:
            print("goose")
        else:
            print(number)

duck_goose(20)