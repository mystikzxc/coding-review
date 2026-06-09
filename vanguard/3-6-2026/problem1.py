'''
Part 1: modulo warmup

For numbers 1 to n:
If the number is divisible by 3, print "goose".
Otherwise, print "duck".
'''

def duck_goose(n):
    for number in range(1, n + 1):

        if number % 3 == 0:
            print("goose")
        else:
            print("duck")

duck_goose(10)