import random

print("=== NUMBER GUESSING GAME ===")
print("\nChoose difficulty:")
print("1. Easy (1-50, 10 attempts)")
print("2. Medium (1-100, 7 attempts)")
print("3. Hard (1-200, 5 attempts)")

choice = int(input("\nEnter your choice (1/2/3): "))

if choice == 1:
    max_number = 50
    attempts = 10
elif choice == 2:
    max_number = 100
    attempts = 7
elif choice == 3:
    max_number = 200
    attempts = 5
else:
    print("Invalid choice!")
    exit()

number = random.randint(1, max_number)

print(f"\nGuess the number between 1 and {max_number}.")
print(f"You have {attempts} attempts.\n")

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