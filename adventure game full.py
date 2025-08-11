#I have created a small spaceship blast off introduction which is amazing
#I also put first name prompt to make the program acknowledge the user in its intro and reminders
name = input('\n What is your first name?        ')
print(f'\n******* {name.capitalize()} ********Welcome to Bat-monkey adventure game!!!')#welcome remark
print()#spacing output
print('        ^       ')
print('      /   \     ')
print('     |  s  |       ')
print('     |  p  |      ')
print('     |  A  |        ')
print('     |  C  |        ')
print('     |- E -|       ')
print('    / \ X/  \        ')
print('  0000000000000000               ')

planet = input('You are in a spaceX capsule for space tourism,\n you see EARTH and MARS ,which planet do tour?     ')
#user makes decision basing on given info
if planet.lower() == 'earth' :#first if
    print('\nYou crush land on earth and see a monkey with bat wings,\n do you RUN from or FIGHT the bat-monkey?     ')
    tour = input('                                                                  ')
    if tour.lower() =='run':
        print('\nYou take off and see a CAR and  a HORSE ,what do you take?')
        response = input('                                                           ')
        if response.lower() == 'car':
            print('\nYou have escaped a bat-monkey, ohh lala you win')
            print('***********YOU win sir************************')
        elif response.lower() == 'horse':
            print('\nThe bat-monkey eats you,ehhhhhhhhhhhhhh. kaboom!!!!!')
            print('\n***********YOU lose sir*****************')
        else :
            response = input('**********PLEASE******TYPE***** the word CAR or HORSE ')
            print(f'{name.capitalize()} good lets begin again you have got that rule.')        
    elif tour.lower() == 'fight':
        print('\nYou see a MISSILE and a GUN ,what do you choose?')
        response = input('                                                           ')
        if response.lower() == 'missile':
            print('\nYou are too smart ,one strike kills the animal, hooray you did it')
            print('***********Boom boom pow you win****************************')
        elif response.lower() == 'gun':
            print('\nYou die badly injured because the bat-monkey never jokes')
            print('\n******************wabidabudabuda you lose,ehhhhh***************')
        else :
            response = input('***********PLEASE*******TYPE******** the word MISSILE or GUN ')
            print(f'{name.capitalize()} good lets begin again you have got that rule.')      
    else :
        tour = input('****************PLEASE*********TYPE the word RUN or FIGHT ')
        print(f'{name.capitalize()} good lets begin again you have got that rule.')       
elif planet.lower() == 'mars':#first elif
    print('\nYou successfully land on mars and meet Trump is the mars \n president who likes galactic immigrants, do you STAY or EXIT mars?  ')
    tour = input('                                                                  ')
    if tour.lower() == 'stay' :#second if
        print('\nIts gonna be great! Then Donald Trump the mars president \n request you to come visit the great wall he build over earth,\n do ACCEPT or DECLINE?')
        response = input('                                                                ')  
        if response.lower() == 'accept':
            print('\nOhh my the wall is invisible ,\n Bazinga !! The wall does not exit .Gotcha but you win')
            print('\n********THANKS for touring**************')
        elif response.lower() == 'decline':
            print('\nOhhh so you want to make earth great\n not mars nah its a bad\n decision')
            print('\n************BOOOO you loss***********') 
        else :
            response = input('\n********PLEASE******TYPE the word ACCEPT or DECLINE ')
            print(f'{name.capitalize()} good lets begin again you have got that rule.')

    elif tour.lower() == 'exit':#second elif
        print('\nYour space capsule lacks fuel to take on the next journey\n and you have to request Trump ,do you say PLEASE or BOO to him?')
        response = input('                                                                                ')
        if response.lower() == 'please':
            print('\nYou are free to go on earth using mars fuel, tell poocky joe God bless america\nyou win surprise !!!!!')
            print('\n**************THANKS for playing ******************************')
        elif response.lower() == 'boo':
            print('\nAm gonna be a dictator for three days ,arrest these spies\never use words like smart on me if you want freedom')
            print('\n**************Bazinga you lose ***********************************') 
        else :
            response = input('\n ***********PLEASE********TYPE the word PLEASE or BOO')
            print(f'{name.capitalize()} good lets begin again you have got that rule.')        
    else :#second else
        tour = input('\n****PLEASE*******TYPE the word STAY or EXIT ')
        print(f'{name.capitalize()} good lets begin again you have got that rule.')

else :#first else
    planet = input('\n****PLEASE*** TYPE the word EARTH  or  MARS to continue;     ')
    print(f'{name.capitalize()} good lets begin again you have got that rule.')