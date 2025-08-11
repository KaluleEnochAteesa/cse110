def word_guessing_game(secret_word):
    print("Welcome to the word guessing game!")
    hint = ['_' for _ in secret_word]
    print("Your initial hint is: " + ' '.join(hint))
    guess_count = 0

    while True:
        guess = input("What is your guess? ")
        guess_count += 1

        if len(guess) != len(secret_word):
            print("Sorry, the guess must have the same number of letters as the secret word.")
            continue

        for i in range(len(secret_word)):
            if secret_word[i] == guess[i]:
                hint[i] = guess[i].upper()
            elif guess[i] in secret_word:
                hint[i] = guess[i].lower()

        if guess.lower() == secret_word.lower():
            print("Congratulations! You guessed it!")
            print("It took you {} guesses.".format(guess_count))
            break
        else:
            print("Your hint is: " + ' '.join(hint))

# Call the function with the secret word
word_guessing_game("mosiah")
