import random

# for number guesssing game

# low_num = 1
# high_num = 100
# answer = random.randint(low_num, high_num)
# print(answer)
# guesses = 0
# is_running =True

# print("Python guessing game")
# print(f"Select a number between {low_num} and {high_num}")

# while is_running:
#     guess = input("Enter your guessing number: ")

#     if guess.isdigit():
#         guess = int(guess)
#         guesses += 1

#         if guess < low_num or guess > high_num:
#             print("Selected number is out of range.")
#             print(f"Please! enter a number between {low_num} and {high_num}.")
#         elif answer < guess:
#             print(f"Too high! Try again.")
#         elif answer > guess:
#             print(f"Too low!  Try again.")
#         else:
#             print(f"Correct! The answer is {guess}.")
#             print(f"No of guesses: {guesses}")
#             is_running = False
#     else:
#         print("Invlid Guess.")
#         print(f"Please! enter a number between {low_num} and {high_num}.")

# for rock paper scissors
options = ("rock", "paper", "scissors")
score = 0
is_running = True

while is_running:
    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice print (rock, paper, scissors): ")

        print(f"Player: {player}")
        print(f"Computer: {computer}")


        if player == computer:
            print("Tie!")
        elif player == "rock" and computer == "scissors":
            print("Player Wins!")
        elif player == "paper" and computer == "rock":
            print("Player Wins!")
        elif player == "scissors" and computer == "paper":
            print("Player Wins!")
        else:
            print("Player Lose!")
        
        paly_again = input("Play again ?(y/n): ").lower()
        if not paly_again == 'y':
            is_running = False

print("Thanks for playing")