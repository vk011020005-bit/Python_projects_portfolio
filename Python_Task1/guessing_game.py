import random

number = random.randint(1, 100)

print("===== Number Guessing Game =====")
print("Guess a number between 1 and 100")

attempts = 5

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Congratulations! Correct Guess!")
        break

    elif guess > number:
        print("Too High!")

    else:
        print("Too Low!")

    attempts -= 1
    print("Attempts left:", attempts)

if attempts == 0 and guess != number:
    print("Game Over!")
    print("Correct number was:", number)