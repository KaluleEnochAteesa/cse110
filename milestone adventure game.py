print('******Welcome to Bat-monkey adventure game!!!')#welcome remark
print()#spacing output
planet = input('You are in a spaceX capsule for space tourism, you see EARTH and MARS ,which planet do tour?     ')
#user makes decision basing on given info
if planet.lower() == 'earth' :
    print('You crush land on earth and see a monkey with bat wings,do you RUN from or FIGHT the bat-monkey?     ')
    
elif planet.lower() == 'mars':
    print(' You successfully land on mars and meet Trump is the mars president who likes galactic immigrants, do you STAY or EXIT mars?  ')
    
else :
    planet = input('****PLEASE*** TYPE the word EARTH  or  MARS to continue;     ')