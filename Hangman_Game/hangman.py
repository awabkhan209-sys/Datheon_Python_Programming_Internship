
"""
HANGMAN GAME
Python Programming Internship Project
Developer: Awab Khan

Rules:
- Guess the hidden word one letter at a time.
- You have 6 incorrect attempts.
- Repeated guesses do not reduce attempts.
"""

import random

# English Word List
WORDS = [
    "the", "and", "home", "school", "computer",
    "python", "software", "programming", "internet",
    "website", "project", "student", "teacher",
    "education", "technology", "security", "network",
    "database", "system", "information", "business",
    "service", "development", "design", "application",
    "mobile", "digital", "marketing", "language",
    "function", "variable", "random", "keyboard",
    "monitor", "science", "university", "library",
    "friend", "family", "country", "history",
    "picture", "music", "health", "customer",
    "product", "payment", "message", "support",
    "communication", "practice", "knowledge",
    "success", "learning", "training", "portfolio",
    "analysis", "important", "creative", "solution",
    "management", "professional", "environment",
    "intelligence", "engineering", "transport",
    "restaurant", "holiday", "weather", "nature",
    "garden", "building", "calendar", "document",
    "chapter", "question", "answer", "decision",
    "strategy", "performance", "experience",
    "opportunity", "certificate"
]

# ASCII Hangman Stages (0 to 6 wrong guesses)
HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]


# Display current game status
def display_game(secret_word, guessed_letters, wrong_guesses):

    print(HANGMAN_STAGES[wrong_guesses])

    masked_word = " ".join(
        letter.upper() if letter in guessed_letters else "_"
        for letter in secret_word
    )

    print("Word:        ", masked_word)
    print("Wrong tries: ", wrong_guesses, "/ 6")
    print(
        "Guessed:     ",
        " ".join(sorted(guessed_letters)).upper() or "None"
    )
    print()


# Get valid letter from user
def get_letter():

    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter (A-Z).")

        else:
            return guess


# Main game function
def play_game():

    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       H A N G M A N")
    print("================================")
    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.\n")

    while wrong_guesses < max_attempts:

        display_game(
            secret_word,
            guessed_letters,
            wrong_guesses
        )

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):

            print("Congratulations!")
            print("You guessed the word:", secret_word.upper())
            return

        guess = get_letter()

        # Prevent duplicate guesses
        if guess in guessed_letters:

            print(
                f"You already guessed '{guess.upper()}'. "
                "Try another letter.\n"
            )
            continue

        guessed_letters.add(guess)

        # Check guessed letter
        if guess in secret_word:

            print(
                f"Correct! '{guess.upper()}' "
                "is in the word.\n"
            )

        else:

            wrong_guesses += 1

            print(
                f"Sorry! '{guess.upper()}' "
                "is not in the word.\n"
            )

    # Game over
    display_game(
        secret_word,
        guessed_letters,
        wrong_guesses
    )

    print("GAME OVER!")
    print("You ran out of attempts.")
    print("The hidden word was:", secret_word.upper())


# Main program with replay option
def main():

    while True:

        play_game()

        play_again = input(
            "\nWould you like to play again? (y/n): "
        ).strip().lower()

        if play_again not in ("y", "yes"):

            print("\nThanks for playing Hangman!")
            print("Goodbye!")
            break

        print("\nStarting a new game...\n")


# Program execution
if __name__ == "__main__":
    main()
