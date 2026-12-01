# Texas Word Guessing Game

**Author:** Nichole McCain  
**Course:** CIS256 - Fall 2026  
**Assignment:** Programming Assignment 4

## Project Overview

This project is a Texas-themed word guessing game written in Python.
The player attempts to uncover a randomly selected word by guessing
one letter at a time.

I chose a Texas theme to incorporate words associated with the
Lone Star State, including bluebonnet, armadillo, longhorn, and alamo.

## Game Features

- Random selection from a list of 12 Texas-themed words.
- Six incorrect attempts per game.
- Correct letters are revealed in their proper positions.
- All occurrences of repeated letters are revealed.
- Letters can be guessed in any order.
- Uppercase and lowercase input is accepted.
- Invalid and duplicate guesses do not reduce remaining attempts.
- Winning and losing messages are displayed.

## Project Files

- `guess_the_word.py` - Main game and supporting functions.
- `test_guess_the_word.py` - Automated pytest tests.
- `README.md` - Project documentation.

## How to Run the Game

Python 3 is required.

Open a terminal in the project directory and run:

```bash
python guess_the_word.py
```

Enter one letter at a time when prompted.

## Automated Testing

The project uses pytest to verify individual functions and
complete game scenarios.

Install pytest if needed:

```bash
python -m pip install pytest
```

Run the automated tests:

```bash
python -m pytest -v
```

### Test Coverage

- Random word selection
- Correct and incorrect guesses
- Hidden word display
- Repeated letters
- Guesses in any order
- Word completion
- Valid and invalid input
- Winning and losing scenarios
- Duplicate guess handling

### Test Results

- Python version: 3.10.4
- pytest version: 8.3.3
- Total tests: 19
- Passed: 19
- Failed: 0

All automated tests passed on December 1, 2026.

## Version Control

Git and GitHub were used throughout development to track changes
to the game logic, input validation, and automated tests.

