# i added color blue to the good comments and guiding instrutions
# i added color red to notifications that showed that you were failing the game

print(u'              \u001b[34;1mWelcome to the word guessing game!\u001b[0m  ')
print()
print(u'\u001b[34;1mThat hint below shows you the number\n of letters in the word your are to guess\n\u001b[0m')
#secret word stored
secret = 'HOWDY'
#counting guesses
count = 0
# declaring guess
guess = ''
#repeat guessing as long as 'GOD' is not the guess
word_length = int(len(secret))

hint =''#hint to loops



print(u'\u001b[34;1m Your hint is :\u001b[0m' + ' _ ' * word_length)
print()



while guess.upper() != secret :
    count = count + 1
    guess = str(input('What is your guess?    '))

    while len(guess) != len(secret) :#compare length
        print(u'\u001b[31mSorry, the guess must have the same number of letters as the secret word.\n\u001b[0m')
        count = count + 1
        guess = str(input('What is your guess?    '))


        #condition for playing
        if guess.upper() == secret :
            print(u'\u001b[34;1mCongratulations! You guessed it!\u001b[0m')
        else :
            print('Your guess was not correct.\n') 
            
print(f'\u001b[34;1mIt took you {count} guesses.\u001b[0m')        

