#activite'
user = str(input('Type your favourite letter ;  '))
word = 'commitment'
for letter in word :
        if letter == user.lower() :
            print(f'_' ,end = '')
        else :
            print(f'{letter.lower()}' ,end = '')    

import matplotlib.pyplot as plt            