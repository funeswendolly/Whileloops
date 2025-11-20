import random

print("=== guessing the number ===")
secret = random.randint(1, 20)
current_attempt = 0
current_guess = None

while current_guess != secret and current_attempt <= 3:
    current_attempt += 1
    guess: int = int(input("guess a number between 1 and 20: "))

    if guess < secret:
        print(f"{guess} is too low.")
        continue

    if guess > secret:
        print(f"{guess} is too high.")
        continue
    if guess == secret:
        print(f"you guessed the secret number {guess} in {current_attempt} attempts.")
    else:
     print(f"you failed to guess the secret number {secret} in 4 attempts.")