import random

while True:
    secret_number = random.randint(1, 20)
    print("\nI am thinking of a number between 1 and 20!")
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Opps! Type a number only")
            continue

        attempts = attempts + 1

        if guess > secret_number:
            print("Too High :)")
        elif guess < secret_number:
            print("Too Low :)")
        else:
            print("Correct! You won :)", "your attempts: ", attempts)
            break

    choice = input("Play again? (yes/no): ").strip().lower()
    if choice != "yes":
        print("Thanks for playing! Goodbye :)")
        break

# ==========================================
# Project: Guess the Number (Game 1)
# Date: 25 Nov 2026
# What I Learned:
# 1. random.randint() দিয়ে গোপন সংখ্যা নেওয়া
# 2. try-except দিয়ে ভুল ইনপুট (ValueError) আটকানো
# 3. দুইটি while True লুপ (Outer & Inner) ও break ব্যবহার
# 4. .strip().lower() দিয়ে ইউজার ইনপুট পরিষ্কার করা
# ==========================================