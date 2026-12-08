import random

secret = random.randint(1, 20)
tries = 5

for attempt in range(1, tries + 1):
    while True:
        raw = input(f"Try {attempt}/{tries} - Guess (1-20): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Enter valid integer.")
            continue

        if guess < 1 or guess > 20:
            print("Enter valid number between 1 and 20.")
            continue

        break

    if guess == secret:
        print("Correct!")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")
else:
    print(f"Out of tries! Number was {secret}.")