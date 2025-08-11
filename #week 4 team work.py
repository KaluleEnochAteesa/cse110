#week 4 team work
#import math


#answer = math.pi *1
#print(f'\n {answer}')


import random

magic_number = random.randint(1,10)
guess = float(input('What is your guess ?   '))
while guess != magic_number :
    if guess < magic_number:
        print('Higher')
    elif guess > magic_number:
        print('Lower')
print('You guessed the number !')     
    
     



   

        