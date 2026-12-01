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


def select_word():
    """Select and return a random word from the word list."""
    return random.choice(WORDS)


def display_word(word, guessed_letters):
    """Display correctly guessed letters and hide the remaining letters."""
    displayed_letters = []

    # Check each letter so repeated letters are also revealed.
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


# Temporarily test the letter guessing functions.
if __name__ == "__main__":
    print("Welcome to the Texas Word Guessing Game!")

    word = "bluebonnet"
    guessed_letters = set()

    print("Hidden word:", display_word(word, guessed_letters))

    guess = input("Guess a letter: ").lower().strip()

    if process_guess(word, guess, guessed_letters):
        print("Correct guess!")
    else:
        print("Incorrect guess.")

    print("Updated word:", display_word(word, guessed_letters))
