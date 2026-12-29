import random


MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 5


def get_guess(attempt_number):
    """Read and validate a guess without using an attempt for invalid input."""
    while True:
        raw_value = input(
            f"\nAttempt {attempt_number} of {MAX_ATTEMPTS} - "
            f"Enter a number from {MIN_NUMBER} to {MAX_NUMBER}: "
        ).strip()

        try:
            guess = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if not MIN_NUMBER <= guess <= MAX_NUMBER:
            print(f"Out of range. Enter a number from {MIN_NUMBER} to {MAX_NUMBER}.")
            continue

        return guess


def get_distance_hint(difference):
    """Return a hint describing how close the guess is to the secret number."""
    if difference <= 5:
        return "Very close!"
    elif difference <= 15:
        return "Close, but there is still some distance."
    else:
        return "Very far away!"


def get_rank(attempts):
    """Return the rank earned for a successful game."""
    ranks = {
        1: "Excellent!",
        2: "Very good!",
        3: "Good!",
        4: "Accepted!",
        5: "You won by luck!",
    }
    return ranks[attempts]


def play_round():
    """Run one round of the number guessing game."""
    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    print("\n" + "=" * 40)
    print("           NUMBER GUESSING GAME")
    print("=" * 40)
    print(f"I'm thinking of a number from {MIN_NUMBER} to {MAX_NUMBER}.")
    print(f"You have {MAX_ATTEMPTS} attempts to guess it.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        remaining_attempts = MAX_ATTEMPTS - attempt
        print(f"\nAttempts used: {attempt - 1}")
        print(f"Attempts remaining before this guess: {MAX_ATTEMPTS - attempt + 1}")

        guess = get_guess(attempt)

        if guess == secret_number:
            print("\nCongratulations! You guessed the number.")
            print(f"Number of attempts: {attempt}")
            print(f"Rank: {get_rank(attempt)}")
            return

        difference = abs(secret_number - guess)
        distance_hint = get_distance_hint(difference)

        if guess < secret_number:
            print("The secret number is higher.")
        else:
            print("The secret number is lower.")

        print(distance_hint)
        print(f"Attempts remaining: {remaining_attempts}")

    print("\nGame over! You have used all 5 attempts.")
    print(f"The secret number was {secret_number}.")
    print("Rank: No rank (the number was not guessed).")


def ask_to_play_again():
    """Ask whether the player wants to start another round."""
    while True:
        answer = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("Invalid choice. Please enter yes or no.")


def main():
    """Start the game and repeat rounds when requested."""
    print("Welcome to the Number Guessing Game!")

    while True:
        play_round()

        if not ask_to_play_again():
            print("\nThank you for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
