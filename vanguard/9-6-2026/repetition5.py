'''
5. FizzBuzz style repetition
'''

def vanguard_tech(n):
    for number in range(1, n + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("VanguardTech")
        elif number % 3 == 0:
            print("Vanguard")
        elif number % 5 == 0:
            print("Tech")
        else:
            print(number)

vanguard_tech(15)