import random
 
magic_number = random.randint(1, 100)
 
guess_number = int(input("What is your Guess: "))
 
while guess_number != magic_number:
 
    if magic_number < guess_number:
        print("Lower")
        guess_number = int(input("What is your Guess: "))
 
    elif magic_number > guess_number:
        print("Higher")
        guess_number = int(input("What is your Guess: "))
 
 
print("You guessed it!")