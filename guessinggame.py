import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to Number Guessing Game!")

while True:
    guess = int(input("Guess a number (1-100): "))
    attempts += 1

    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You won!")
        print("Total attempts:", attempts)
        break
