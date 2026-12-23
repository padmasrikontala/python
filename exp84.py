import random
secret_number = random.randint(1, 100)
guess = 0
while guess != secret_number:
    guess = int(input("Guess a number from 1 to 100: "))
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct! You guessed it.")