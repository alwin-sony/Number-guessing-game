print("=== NUMBER GUESSING GAME ===")
print("Guess the number between 1 and 100.")
print("You have 7 attempts.\n")
import random
number=random.randint(1,100)
attempts = 7
while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Correct! You guessed the number.")
        break
    elif guess > number:
        print("Too high!")
    else:
        print("Too low!")

    attempts -= 1
    print("Attempts left:", attempts)
if attempts == 0:
    print("Game Over!")
    print("The number was:", number)