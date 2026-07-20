import random

# List of predefined words
words = ["asta", "goku", "luffy", "python", "bankai","naruto","zoro","levi","saitama","itachi","madara","eren yeager","jackie","shanks"]

# Randomly select a word
word = random.choice(words)

# Store guessed letters
guessed = []

# Maximum incorrect guesses
wrong_guesses = 0
max_wrong = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")

while wrong_guesses < max_wrong:

    # Display the word
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if the word is completely guessed
    if "_" not in display:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    # Check for repeated guess
    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    # Check the guess
    if guess in word:
        print("✅ Correct!")
    else:
        wrong_guesses += 1
        print("❌ Wrong!")
        print("Remaining chances:", max_wrong - wrong_guesses)

else:
    print("\n💀 Game Over!")
    print("The correct word was:", word)