# Welcome to the Hangman game


import random

# List of 5 words to guess from
words = ["india", "russia", "canada", "china", "japan"]
secret_word = random.choice(words)
display = ["_" for _ in secret_word]
wrong_guesses = 0
max_wrong = 6
guessed_letters = []

print("Welcome to Hangman!")
print("Guess the counry name, one letter at a time .")
print("You can make up to 6 wrong guesses.\n")
print("Word: ", " ".join(display))

# Main loop
while wrong_guesses < max_wrong and "_" in display:
    guess = input("\nEnter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter! Try another.")
        continue
    guessed_letters.append(guess)
    if guess in secret_word:
        print("Good! That letter is in the word.")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        print("Sorry, that letter is not in the word.")
        wrong_guesses += 1
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}")

    # Show current progress
    print("Word: ", " ".join(display))
    print("Guessed letters: ", ", ".join(guessed_letters))

#  check win or lose
print("\n" + "="*100)
if "_" not in display:
    print("Congratulations! You won!")
    print(f"The word was: {secret_word}")
else:
    print("Game Over! You lost.")
    print(f"The word was: {secret_word}")
print("="*100)