# Nichole McCain
# CIS256 Fall 2026
# Programming Assignment 4

# Texas Word Guessing Game
# Players guess letters to uncover a randomly selected Texas-themed word.

import random


# List of words associated with Texas.
WORDS = [
    "bluebonnet",
    "armadillo",
    "longhorn",
    "alamo",
    "cowboy",
    "pecan",
    "rodeo",
    "mesquite",
    "ranch",
    "mockingbird",
    "brisket",
    "wildflower"
]

MAX_ATTEMPTS = 6


def select_word():
    """Select and return a random word from the word list."""
    return random.choice(WORDS)


def display_word(word, guessed_letters):
    """Display guessed letters and hide the remaining letters."""
    displayed_letters = []

    # Reveal every occurrence of a correctly guessed letter.
    for letter in word:
        if letter in guessed_letters:
            displayed_letters.append(letter)
        else:
            displayed_letters.append("_")

    return " ".join(displayed_letters)


def process_guess(word, guess, guessed_letters):
    """Record a guessed letter and determine whether it is correct."""
    guessed_letters.add(guess)
    return guess in word


def is_valid_guess(guess):
    """Check that the player entered one English letter."""
    return len(guess) == 1 and guess in "abcdefghijklmnopqrstuvwxyz"


def is_word_guessed(word, guessed_letters):
    """Check whether all letters in the word have been guessed."""
    return all(letter in guessed_letters for letter in word)


def play_game():
    """Run the Texas word guessing game."""
    word = select_word()
    guessed_letters = set()
    attempts = MAX_ATTEMPTS

    print("Welcome to the Texas Word Guessing Game!")
    print("How well do you know the Lone Star State?")
    print("Guess the hidden Texas-themed word one letter at a time.")
    print("You have six incorrect attempts before the game ends.")

    # Continue playing until the word is guessed or attempts run out.
    while attempts > 0 and not is_word_guessed(word, guessed_letters):
        print("\nWord:", display_word(word, guessed_letters))
        print("Attempts remaining:", attempts)

        if guessed_letters:
            print("Letters guessed:", ", ".join(sorted(guessed_letters)))

        guess = input("Guess a letter: ").strip().lower()

        # Invalid entries do not count against the player.
        if not is_valid_guess(guess):
            print("Please enter one letter from A to Z.")
            continue

        # Prevent repeated guesses from using another attempt.
        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        if process_guess(word, guess, guessed_letters):
            print("Correct guess!")
        else:
            attempts -= 1
            print("Incorrect guess.")

    # Display the final result.
    if is_word_guessed(word, guessed_letters):
        print("\nCongratulations, partner!")
        print("You correctly guessed the word:", word)
    else:
        print("\nYou're out of attempts!")
        print("The correct word was:", word)

    print("Thanks for playing the Texas Word Guessing Game!")


# Prevent the game from starting automatically during pytest imports.
if __name__ == "__main__":
    play_game()
