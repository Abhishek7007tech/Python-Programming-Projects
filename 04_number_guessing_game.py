"""Guess a randomly selected number between 1 and 100."""

import random

def main():
    secret = random.randint(1, 100)
    attempts = 0
    print("Guess the number (1 to 100).")
    while True:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            if not 1 <= guess <= 100:
                print("Enter a number from 1 to 100.")
            elif guess < secret:
                print("Too low. Try again.")
            elif guess > secret:
                print("Too high. Try again.")
            else:
                print(f"Correct! You got it in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a whole number.")

if __name__ == "__main__":
    main()
