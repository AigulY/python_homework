# Task 4: Closure Practice
def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        if letter in guesses:
            print("You guessed that letter already.")
            return False

        guesses.append(letter)

        display = ""
        for char in secret_word:
            if char in guesses:
                display += char
            else:
                display += "_"

        print(display)

        return "_" not in display

    return hangman_closure

# game setup
secret = input("Enter the secret word: ").lower()
game = make_hangman(secret)

done = False
while not done:
    guess = input("Guess a letter: ").lower()
    done = game(guess)

print("You guessed the word!")