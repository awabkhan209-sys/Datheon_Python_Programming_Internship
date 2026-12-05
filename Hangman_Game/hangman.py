# Hangman Game (Python)

## Project overview
A terminal-based Hangman game. The computer selects a random English word and the player guesses it one letter at a time.

## Requirements
- Python 3
- VS Code, PyCharm, or any Python editor
- No external libraries are required (uses Python's built-in `random` module)

## How to run
1. Extract the project ZIP.
2. Open the folder in VS Code or another editor.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python hangman.py
   ```

## Game features
- Random word selection using `random.choice()`.
- Six incorrect attempts.
- ASCII gallows changes after each incorrect guess.
- Correctly guessed letters are revealed.
- Previously guessed letters are tracked in a set.
- Repeated guesses do not deduct an attempt.
- Input validation (only one alphabetic letter is accepted).
- Win/loss messages and replay option.

## Main concepts used
- Variables and data types
- Lists and strings
- Sets
- Loops and conditional statements
- Functions
- User input and output
- The `random` module

## Customizing the word list
Open `hangman.py` and add or remove words in the `WORDS` list. Keep words in lowercase and put quotation marks around each word.
