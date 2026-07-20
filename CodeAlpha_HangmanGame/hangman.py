import random

# Predefined list of 5 simple words
words = ["python", "apple", "coding", "guitar", "planet"]

# Pick a random word from the list
secret_word = random.choice(words)

# Set up tracking variables
guessed_letters = []
wrong_guesses = 0
max_tries = 6

print("Welcome to Hangman!")

# Main game loop
while wrong_guesses < max_tries:
    # Build the display string showing revealed letters or underscores
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if all letters have been guessed (no underscores left)
    if "_" not in display:
        print("Congrats! You guessed the word:", secret_word)
        break

    print("Wrong guesses remaining:", max_tries - wrong_guesses)

    # Get input from user and convert to lowercase
    guess = input("Guess a letter: ").lower().strip()

    # 1. Handle invalid input: check if empty, multi-character, or non-alphabet (numbers/symbols)
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter a single letter (a-z).")
        continue

    # 2. Prevent duplicate guesses: check if the letter was already tried
    if guess in guessed_letters:
        print("You already guessed that letter. Try a different one!")
        continue

    # Store valid, non-duplicate guess
    guessed_letters.append(guess)

    # Check if the guessed letter is in the secret word
    if guess in secret_word:
        print("Good guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# If the player runs out of tries
if wrong_guesses == max_tries:
    print("\nGame over! You ran out of attempts. The word was:", secret_word)