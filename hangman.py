
import random

words = ["python", "apple", "laptop", "coding", "program"]
secret_word = random.choice(words)

guessed_letters = []
wrong_attempts = 0
max_attempts = 6

hangman_stages = [
    """
     -----
     |   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

print("================================")
print("       HANGMAN WORD GAME")
print("================================")

while wrong_attempts < max_attempts:

    print(hangman_stages[wrong_attempts])
    print("Guessed letters:", guessed_letters)

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Wrong attempts:", wrong_attempts, "/", max_attempts)

    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed:", secret_word)
        print("You won!")
        break

    guess = input("\nGuess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_attempts += 1
        print("Wrong guess!")

if wrong_attempts == max_attempts:
    print(hangman_stages[wrong_attempts])
    print("\nGame Over!")
    print("The word was:", secret_word)

print("\nThanks for playing Hangman!")
