import random

secret = random.randint(1,50)
attempts = 0
print("Welcome to guessing game")

while True:
    guess = int(input("Enter a guess between 1-50:"))
    if guess > secret:
        print("Too Big")
        attempts += 1
    elif guess < secret :
        print("Too Small")
        attempts += 1
    elif guess == secret:
        print(f"You won in {attempts} attempt(s)")
        break

