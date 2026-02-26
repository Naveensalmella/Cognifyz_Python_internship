import random
random_number = random.randint(1, 100)
guess = 0

while guess != random_number:
    guess = int(input("Guess a number between 1 and 100: "))
    
    if guess < random_number:
        print("Too low! Try again.")
    elif guess > random_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {random_number} correctly!")