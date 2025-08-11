# Secret word
secret_word = "copilot"

# Counter for guesses
guess_count = 0

# Function to generate hint
def generate_hint(secret_word, guess):
    hint = ''
    for i in range(len(secret_word)):
        if guess[i] not in secret_word:
            hint += '_'
        elif guess[i] != secret_word[i]:
            hint += guess[i].lower()
        else:
            hint += guess[i].upper()
    return hint

while True:
    # Prompt the user for a guess
    guess = input("Enter your guess: ")

    # Check if the guess length is correct
    if len(guess) != len(secret_word):
        print("The length of your guess does not match the length of the secret word. Please try again.")
        continue

    # Increase the guess count
    guess_count += 1

    # Generate the hint
    hint = generate_hint(secret_word, guess)
    print(f"Hint: {hint}")

    # Check if the guess is correct
    if guess.lower() == secret_word.lower():
        print("Congratulations! You've guessed the word correctly.")
        print(f"It took you {guess_count} guesses.")
        break
    else:
        print("Sorry, that's not correct. Please try again.")
