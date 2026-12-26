# Number Guessing Game using a while loop

import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")

while True:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too high! Try a lower number.")

    elif guess < secret_number:
        print("Too low! Try a higher number.")

    else:
        print("\nCongratulations! You guessed the correct number.")
        print("The secret number was:", secret_number)
        print("Total attempts:", attempts)
        break
