import random

WORDS = ["python", "laptop", "garden", "rocket", "planet"]
MAX_WRONG = 6


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("Welcome to Hangman!")
    while wrong < MAX_WRONG:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\nWord: {display}")
        print(f"Guessed: {', '.join(guessed) or '-'} | Tries left: {MAX_WRONG - wrong}")

        letter = input("Guess a letter: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            print("Please enter a single letter.")
        elif letter in guessed:
            print("You already guessed that.")
        else:
            guessed.append(letter)
            if letter in word:
                print("Correct!")
                if all(c in guessed for c in word):
                    print(f"\nYou won! The word was '{word}'.")
                    return
            else:
                wrong += 1
                print("Wrong!")

    print(f"\nGame over. The word was '{word}'.")


if __name__ == "__main__":
    play()
