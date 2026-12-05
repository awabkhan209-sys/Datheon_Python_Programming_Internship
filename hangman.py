"""
HANGMAN GAME
A terminal-based word guessing game.

Rules:
- Guess the hidden word one letter at a time.
- You have 6 incorrect attempts.
- Repeated guesses do not reduce your attempts.
- Correct guesses reveal every matching letter.
"""

import random

WORDS = [
    "the", "and", "home", "school", "computer", "python", "software",
    "programming", "internet", "website", "project", "student", "teacher",
    "education", "technology", "security", "network", "database", "system",
    "information", "business", "service", "development", "design",
    "application", "mobile", "digital", "marketing", "language",
    "function", "variable", "random", "keyboard", "monitor", "science",
    "university", "library", "friend", "family", "country", "history",
    "picture", "music", "health", "customer", "product", "payment",
    "message", "support", "communication", "practice", "knowledge",
    "success", "learning", "training", "portfolio", "internet",
    "analysis", "computer", "security", "available", "important",
    "beautiful", "creative", "challenge", "solution", "management",
    "professional", "environment", "intelligence", "engineering",
    "application", "transport", "restaurant", "holiday", "weather",
    "nature", "garden", "building", "calendar", "document", "chapter",
    "question", "answer", "decision", "strategy", "performance",
    "experience", "opportunity", "certificate", "programming"
]

HANGMAN_STAGES = [
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    ========="""
]


def display_game(secret_word, guessed_letters, wrong_guesses):
    """Display the gallows, masked word, and guessed letters."""
    print(HANGMAN_STAGES[wrong_guesses])
    masked_word = " ".join(
        letter.upper() if letter in guessed_letters else "_"
        for letter in secret_word
    )
    print("\nWord:       ", masked_word)
    print("Wrong tries:", wrong_guesses, "/ 6")
    print("Guessed:    ", " ".join(sorted(guessed_letters)).upper() or "None")
    print()


def get_letter():
    """Read and validate one alphabetic letter from the player."""
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter (A-Z).")
        else:
            return guess


def play_game():
    """Run one complete Hangman game."""
    secret_word = random.choice(WORDS).lower()
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("        H A N G M A N")
    print("================================")
    print("Guess the hidden word, one letter at a time.")
    print("You have 6 incorrect attempts. Good luck!\n")

    while wrong_guesses < max_attempts:
        display_game(secret_word, guessed_letters, wrong_guesses)

        # Check whether the player has revealed every letter.
        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You guessed the word:", secret_word.upper())
            return

        guess = get_letter()

        # A repeated guess must not cost an attempt.
        if guess in guessed_letters:
            print(f"You already guessed '{guess.upper()}'. Try another letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Correct! '{guess.upper()}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"Sorry! '{guess.upper()}' is not in the word.\n")

    display_game(secret_word, guessed_letters, wrong_guesses)
    print("Game over! You ran out of attempts.")
    print("The hidden word was:", secret_word.upper())


def main():
    """Offer replay after each game."""
    while True:
        play_game()
        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()

        if play_again not in ("y", "yes"):
            print("\nThanks for playing Hangman. Goodbye!")
            break
        print("\nStarting a new game...\n")


if __name__ == "__main__":
    main()
