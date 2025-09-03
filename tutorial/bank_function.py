def show_balance(balance):
    print(f"The current balance in your account is ${balance:.2f}")
def deposit():
    amount = float(input("Enter an amount you like to deposit: $"))
    if amount < 0:
        print("Enter a valid amount.")
        return 0
    else:
        return amount
def withdraw(balance):
    amount = float(input("Enter an amount you like to withdraw: $"))
    if amount > balance:
        print(f"Please enter less than ${balance} to withdraw.")
        return 0
    elif amount < 0:
        print("Enter a valid amount.")
        return 0
    else:
        return amount
    
def main():
    balance = 0
    is_running = True

    while is_running:
        print("*************************")
        print("Banking Program")
        print("**************************")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("***************************")
        choice = input("Enter You choice: ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
        else:
            print("**************************")
            print("Character you choose is not valid")
    print("***************************")
    print("Thank You for visiting our website.")

if __name__ == "__main__":
    main()
