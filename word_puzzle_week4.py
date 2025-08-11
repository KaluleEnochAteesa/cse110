# Import the colorama module to add color to the output
import colorama
from colorama import Fore, Style

# Initialize colorama
colorama.init()

# Store a secret word in the program
secret_word = "banana"

# Initialize a variable to count the number of guesses
guess_count = 0

# Initialize a variable to store the hint
hint = ""

# Use a loop to generate the initial hint
for letter in secret_word:
    # Replace each letter with an underscore
    hint += "_"

# Print the initial hint in green color
print(Fore.GREEN + "Here is your hint: " + hint)

# Prompt the user for a guess
guess = input("Guess the secret word: ")

# Continue looping as long as the guess is not correct
while guess != secret_word:
    # Increment the guess count by one
    guess_count += 1
    # Print a message in red color to indicate the guess is wrong
    print(Fore.RED + "Sorry, that is not the secret word.")
    # Add a check to verify that the length of the guess is the same as the length of the secret word
    if len(guess) != len(secret_word):
        # Print a message in yellow color to inform the user about the length mismatch
        print(Fore.YELLOW + "The secret word has " + str(len(secret_word)) + " letters. Try again.")
    else:
        # Proceed to give the hint
        # Reset the hint variable
        hint = ""
        # Loop through each letter in the secret word
        for i in range(len(secret_word)):
            # Check if the letter is present in the secret word at that exact spot
            if guess[i] == secret_word[i]:
                # Add the letter to the hint in uppercase
                hint += guess[i].upper()
            # Check if the letter is present in the secret word, but in a different spot
            elif guess[i] in secret_word:
                # Add the letter to the hint in lowercase
                hint += guess[i].lower()
            # Check if the letter is not present at all in the secret word
            else:
                # Add an underscore to the hint
                hint += "_"
        # Print the hint in green color
        print(Fore.GREEN + "Here is your hint: " + hint)
    # Prompt the user for another guess
    guess = input("Guess again: ")

# Print a message in blue color to congratulate the user for guessing the secret word
print(Fore.BLUE + "You got it! The secret word is " + secret_word)

# Calculate the number of guesses and display it at the end
print("You took " + str(guess_count + 1) + " guesses to find the secret word.")

# Reset the color to the default
print(Style.RESET_ALL)