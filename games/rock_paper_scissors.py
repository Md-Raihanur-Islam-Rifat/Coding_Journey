import random

options = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors!")

while True:
    player = input("\nChoose rock, paper, or scissors (or 'quit' to stop): ").strip().lower()

    if player == "quit":
        print(f"\nFinal Score -> You: {player_score} | Computer: {computer_score}")
        if player_score > computer_score:
            print("Overall Winner: You! Congratulations :)")
        elif computer_score > player_score:
            print("Overall Winner: Computer! Better luck next time :(")
        else:
            print("Overall Result: It's a Draw!")
        print("Thanks for playing! Goodbye :)")
        break

    if player not in options:
        print("Invalid choice! Please type rock, paper, or scissors.")
        continue

    computer = random.choice(options)
    print("Computer chose:", computer)

    if player == computer:
        print("It's a Tie!")
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("You Win :)")
        player_score += 1
    else:
        print("Computer Wins! :(")
        computer_score += 1

    print(f"Score -> You: {player_score} | Computer: {computer_score}")

# ==========================================
# Project: Rock, Paper, Scissors (Game 2)
# Date: 25 Nov 2026
# What I Learned:
# 1. random.choice() দিয়ে লিস্ট থেকে র‍্যান্ডম অপশন বেছে নেওয়া
# 2. 'not in' ব্যবহার করে ইউজারের ভুল ইনপুট ফিল্টার (Validate) করা
# 3. একাধিক শর্ত একসাথে মেলাতে 'and' ও 'or' লজিক ব্যবহার
# 4. f-string (f"...") দিয়ে সুন্দরভাবে লাইভ স্কোরবোর্ড দেখানো
# ==========================================
