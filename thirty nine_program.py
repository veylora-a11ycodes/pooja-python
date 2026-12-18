#date: 18-12-2026

secret_number = 7
max_attempts = 3
attempts_used = 0
guess_history = []

print("--- Guess the Secret Number (1 to 10) ---")

# Keep running as long as the player still has attempts left
while attempts_used < max_attempts:
    # Ask the user for a guess and convert it to an integer
    guess = int(input(f"\nAttempt {attempts_used + 1}/{max_attempts} - Enter your guess: "))
    
    # Store the guess in our history list
    guess_history.append(guess)
    attempts_used += 1

    # Check if the guess is correct, too high, or too low
    if guess == secret_number:
        print("Correct! You found the secret number.")
        break  # Exit the while loop immediately on a win
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

# If the loop finished without a correct guess
if secret_number not in guess_history:
    print(f"\nGame Over! The secret number was {secret_number}.")

# Use a for loop to display all guesses made during the game
print("\nYour Guess History:")
for index, past_guess in enumerate(guess_history, start=1):
    print(f"Try {index}: {past_guess}")
