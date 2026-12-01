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


# Run the program directly without executing it during pytest imports.
if __name__ == "__main__":
    print("Welcome to the Texas Word Guessing Game!")
    print("Selected word:", select_word())

