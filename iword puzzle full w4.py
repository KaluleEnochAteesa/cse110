import random

# Define a list of words to choose from
words = ["temple", "moroni", "mosiah", "nephi", "lehi", "alma", "helaman", "mormon", "ether", "jaredite"]

# Select a random word from the list
secret_word = random.choice(words)

# Generate the initial hint
hint = "_" * len(secret_word)

# Prompt the user for a guess
print("Welcome to the word guessing game!")
guess = input("What is your guess? ")

# Continue looping as long as that guess is not correct
guesses = 1
while guess != secret_word:
    # Add a check to verify that the length of the guess is the same as the length of the secret word
    if len(guess) != len(secret_word):
        print("Your guess must be the same length as the secret word.")
    else:
        # Add the hints according to the rules above
        for i in range(len(secret_word)):
            if guess[i] == secret_word[i]:
                hint = hint[:i] + guess[i].upper() + hint[i+1:]
            elif guess[i] in secret_word:
                hint = hint[:i] + guess[i].lower() + hint[i+1:]
        print(hint)
    guess = input("What is your guess? ")
    guesses += 1

# Calculate the number of guesses and display it at the end
print(f"Congratulations! You guessed it in {guesses} guesses.")
