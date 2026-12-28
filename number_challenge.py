
import random
import os

RECORD_FILE = "record.txt"

levels = {
    "1": {
        "name": "Easy",
        "min": 1,
        "max": 20,
        "attempts": 7
    },
    "2": {
        "name": "Medium",
        "min": 1,
        "max": 50,
        "attempts": 6
    },
    "3": {
        "name": "Hard",
        "min": 1,
        "max": 100,
        "attempts": 5
    }
}


def load_record():
    if os.path.exists(RECORD_FILE):
        try:
            with open(RECORD_FILE, "r") as file:
                return int(file.read())

        except (ValueError, OSError):
            return 0

    return 0


def save_record(score):
    best_score = load_record()

    if score > best_score:
        with open(RECORD_FILE, "w") as file:
            file.write(str(score))

        print("New High Score!")


def choose_level():
    print("\nChoose Difficulty:")
    print("1. Easy (1 - 20)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Your choice: ")

        if choice in levels:
            return levels[choice]

        print("Invalid choice! Try again.")


def play_game():
    level = choose_level()

    secret_number = random.randint(
        level["min"],
        level["max"]
    )

    attempts = level["attempts"]

    print("\nDifficulty:", level["name"])
    print("Guess the secret number!")
    print("You have", attempts, "attempts.")

    while attempts > 0:

        try:
            guess = int(input("\nEnter your guess: "))

        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess < level["min"] or guess > level["max"]:
            print("Number is out of range!")
            continue

        if guess == secret_number:
            score = attempts * 10

            print("\nCongratulations! You won!")
            print("Your score:", score)

            save_record(score)
            return

        elif guess < secret_number:
            print("Too low!")

        else:
            print("Too high!")

        attempts -= 1

        print("Attempts left:", attempts)

    print("\nGame Over!")
    print("The secret number was:", secret_number)


def show_record():
    best_score = load_record()

    print("\n========== RECORD ==========")
    print("Best Score:", best_score)
    print("============================")


def main():
    print("================================")
    print("     NUMBER CHALLENGE GAME")
    print("================================")

    while True:
        print("\n1. Start Game")
        print("2. Show Best Score")
        print("3. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            play_game()

        elif choice == "2":
            show_record()

        elif choice == "3":
            print("Thanks for playing!")
            break

        else:
            print("Invalid option!")


main()
