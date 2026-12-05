
# CodeAlpha Internship - Task 1
# Project: Hangman Game

import random


def hangman():

    # Predefined list of words
    words = ["python", "computer", "program", "student", "keyboard"]

    # Select a random word
    secret_word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word one letter at a time.")
    print("You have 6 incorrect attempts.")

    # Main game loop
    while incorrect_guesses < max_attempts:

        # Display the current word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Incorrect guesses:", incorrect_guesses)
        print("Guessed letters:", guessed_letters)

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            print("The word was:", secret_word)
            return

        # Take input from player
        guess = input("\nEnter a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        # Check duplicate guess
        if guess in guessed_letters:
            print("You already guessed this letter.")
            continue

        # Store guessed letter
        guessed_letters.append(guess)

        # Check the guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

    # Losing condition
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


# Start the game
if __name__ == "__main__":
    hangman()
