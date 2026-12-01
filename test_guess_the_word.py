# Nichole McCain
# CIS256 Fall 2026
# Programming Assignment 4

# Automated tests for the Texas Word Guessing Game.

import pytest

from guess_the_word import (
    WORDS,
    select_word,
    display_word,
    process_guess,
    is_valid_guess,
    is_word_guessed
)


def test_select_word():
    # Verify that randomly selected words belong to the Texas word list.
    for _ in range(20):
        assert select_word() in WORDS


def test_correct_guess():
    # A correct guess should return True and record the letter.
    guessed_letters = set()

    assert process_guess("bluebonnet", "b", guessed_letters) is True
    assert "b" in guessed_letters


def test_incorrect_guess():
    # An incorrect guess should return False but still be recorded.
    guessed_letters = set()

    assert process_guess("bluebonnet", "z", guessed_letters) is False
    assert "z" in guessed_letters


def test_hidden_word():
    # Before any guesses, every letter should be hidden.
    assert display_word("alamo", set()) == "_ _ _ _ _"


def test_repeated_letters():
    # Guessing b should reveal both occurrences in bluebonnet.
    guessed_letters = {"b"}

    assert display_word(
        "bluebonnet", guessed_letters
    ) == "b _ _ _ b _ _ _ _ _"


def test_guesses_in_any_order():
    # Letters should appear in their correct positions regardless
    # of the order in which the player guesses them.
    guessed_letters = set()

    process_guess("alamo", "o", guessed_letters)
    process_guess("alamo", "a", guessed_letters)

    assert display_word("alamo", guessed_letters) == "a _ a _ o"


def test_word_guessed():
    # The game should recognize when every letter has been guessed.
    guessed_letters = {"a", "l", "m", "o"}

    assert is_word_guessed("alamo", guessed_letters) is True


def test_word_not_guessed():
    # The game should continue when letters are still missing.
    guessed_letters = {"a", "l"}

    assert is_word_guessed("alamo", guessed_letters) is False


@pytest.mark.parametrize("guess", ["a", "b", "z"])
def test_valid_guess(guess):
    # Single lowercase English letters should be accepted.
    assert is_valid_guess(guess) is True


@pytest.mark.parametrize("guess", ["", "5", "ab", "!", " "])
def test_invalid_guess(guess):
    # Empty entries, numbers, and multiple characters are invalid.
    assert is_valid_guess(guess) is False
