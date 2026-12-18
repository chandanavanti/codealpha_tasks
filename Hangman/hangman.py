import random


WORDS = ["python", "planet", "garden", "bridge", "castle"]
MAX_INCORRECT_GUESSES = 6


def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = set()
    incorrect_guesses = 0

    print("Welcome to Hangman!")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in word
        )
        print(f"\nWord: {display_word}")
        print(f"Incorrect guesses remaining: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        if all(letter in guessed_letters for letter in word):
            print(f"You win! The word was '{word}'.")
            return

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter.")
        else:
            guessed_letters.add(guess)
            if guess in word:
                print("Good guess!")
            else:
                incorrect_guesses += 1
                print("Sorry, that letter is not in the word.")

    print(f"\nYou ran out of guesses. The word was '{word}'.")


if __name__ == "__main__":
    play_hangman()
