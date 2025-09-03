import random

def spin_row():
    symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]

    result = [random.choice(symbols) for _ in range(3)]
    
    # for symbol in range(3):
    #     result.append(random.choice(symbols))
    return result

def print_row(row):
    print(" | ".join(row))


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0]=="🍒":
            return bet * 5
        elif row[0] == "🍉":
            return bet * 3
        elif row[0] == "🍋":
            return bet * 2
        elif row[0] == "🔔":
            return bet * 4
        elif row[0] == "⭐":
            return bet * 7
    return 0
    

def main():
    balance = 100
    print("Welcome to slot game")
    print("Symbols are: 🍒 🍉 🍋 🔔 ⭐")
    print("*******************************")
    while balance > 0:
        print(f"Current Balance ${balance}")
        print("**************************")
        bet = input("Place your bet amount: $")

        if not bet.isdigit():
            print("Enter a valid number")
            continue 
        bet = int(bet)

        if bet > balance:
            print(f"Unsufficient fund! Current Balance: ${balance}")
            continue

        if bet <= 0:
            print("Bet should be greater than 0.")
            continue
        balance -= bet

        row = spin_row()
        print("Spinning....")
        print("")
        
        print_row(row)

        payout= get_payout(row, bet)
        if payout > 0:
            print(f"Congraluation! You Win ${payout}.")
        else:
            print("Sorry! better luck next time.")

        balance += payout
        play_again = input("Do yo want to play again? (y for yes, n for no): ")
        if(play_again.lower() != 'y'):
            break
        if balance <= 0:
            print("You have 0 balance. Deposit some balance and try again.")

if __name__ == "__main__":
    main()