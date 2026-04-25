import sys
print(sys.platform)

#a = sys.platform
#assert a in 'drawin' ,'this code will not run on window'
print("this will run on only window")

import random
#number = random.randint(1,10)
#print(number)

number = random.randint(1,10)
print(number)
try:
    n = int(input("enter number btw 1 to 10:"))
    if n<0 or n>10:
        print("the number is out of range")
    elif n == number:
        print("the number is same!!! you win the game!!!")
    else :
        print("the number is not same!!! you lose the game")

except Exception as e:
    print("invalid input",e)