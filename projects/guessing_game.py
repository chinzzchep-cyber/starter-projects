import random


def play_game():
    secret = random.randint(1, 100)

    while True:
        try:
            guess = int(input("Guess a number from 1 to 100: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("Correct! You guessed it!")
            break


if __name__ == "__main__":
    play_game()
