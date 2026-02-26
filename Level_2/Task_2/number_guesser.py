import random

lowest = int(input("Enter the lowest number: "))
highest = int(input("Enter the highest number: "))

random_number = random.randint(lowest, highest)
guess = 0

while guess != random_number:
    guess = int(input(f"Guess a number between {lowest} and {highest}: "))
    
    if guess < random_number:
        print("Too low! Try again.")
    elif guess > random_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {random_number} correctly!")