import random

number = random.randint(1,100)
guesses: int

while True:
    mode = input("Easy, medium, or hard mode?\n").lower()
    if mode == "easy": guesses = 10
    elif mode == "medium": guesses = 5
    elif mode == "hard": guesses = 3
    else: continue
    break

current_guesses = 0
while current_guesses < guesses:
    guess = int(input("Guess a number between 1 and 100: "))
    if guess == number:
        print("You win!")
        break
    elif guess > number:
        print("Too high, go lower")
    elif guess < number:
        print("Too low, go higher")
    current_guesses += 1
    print(f"Guesses left: {guesses - current_guesses}")
if guesses-current_guesses==0:
    print(f"You lose\nNumber: {number}")