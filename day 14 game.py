"""
Day 14 - Word Scramble Game
Author: Momina Raheel
Description:
A simple console game where the program scrambles a word and
the player has to guess the original word.
This project helps beginners practice:
- Strings and lists
- Random module
- Loops and conditionals
- User input handling
"""

import random  # for shuffling words

# 1. Create a list of words to scramble
words = ["python", "programming", "challenge", "openai", "developer",
         "computer", "keyboard", "function", "variable", "loop"]

print("Welcome to the Word Scramble Game!")
print("Unscramble the letters to form the correct word.")
print("Type 'quit' at any time to exit.\n")

score = 0  # keep track of player score

# 2. Game loop: pick a word each round
while True:
    # randomly choose a word from the list
    word = random.choice(words)

    # scramble the word (convert to list, shuffle, join back)
    scrambled = list(word)
    random.shuffle(scrambled)
    scrambled_word = ''.join(scrambled)

    print(f"Scrambled word: {scrambled_word}")

    # get player guess
    guess = input("Your guess: ").strip().lower()

    # allow exit
    if guess == "quit":
        print("\nThanks for playing!")
        print(f"Your final score: {score}")
        break

    # check guess
    if guess == word:
        print("✅ Correct! Great job!\n")
        score += 1
    else:
        print(f"❌ Oops! The correct word was '{word}'.\n")

    # optionally ask if they want to continue
    play_again = input("Play another round? (y/n): ").strip().lower()
    if play_again != "y":
        print("\nThanks for playing!")
        print(f"Your final score: {score}")
        break
    print("-" * 40)  # separator for readability
