# Secret word
secret = "HOWDY"

# Counter for guesses
count = 0

# Function to generate hint
def generate_hint(secret, guess):
    hint = ''
    for i in range(len(secret)):
        if guess[i] not in secret:
            hint += '_'
        elif guess[i] != secret[i]:
            hint += guess[i].lower()
        else:
            hint += guess[i].upper()
    return hint

while True:
    # Prompt the user for a guess
    guess = input("Enter your guess: ")

    # Check if the guess length is correct
    if len(guess) != len(secret):
        print("The length of your guess does not match the length of the secret word. Please try again.")
        continue

    # Increase the guess count
    count += 1

    # Generate the hint
    hint = generate_hint(secret, guess)
    print(f"Hint: {hint}")

    # Check if the guess is correct
    if guess.lower() == secret.lower():
        print("Congratulations! You've guessed the word correctly.")
        print(f"It took you {count} guesses.")
        break
    else:
        print("Sorry, that's not correct. Please try again.")
