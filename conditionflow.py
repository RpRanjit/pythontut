# age = 19
# citizen = False
# if age >= 18 and citizen:
#     print("You are eligible for voting")
# else:
#     print("You are not eligible for voting")



name = input("Enter your name: ")
print(f"Hello, {name}")
is_citizen =input("Are you Nepali citizen? (Enter Y for Yes and N for No):")

if is_citizen.upper() == "Y": 
    print("As a Nepali citizen you are capable for voting.")

    age = int(input(f"{name}, Enter you age:"))
    if age >= 18 and age <= 120:
        print(f"You are {age} years old so, you are eligible for voting.")
    else:
        print(f"You are {age} years old so, you are not eligible for voting.")

else:
    print("As for not being Nepali citizen you are not capable for voting.")
    
        
# item = input("What item would you like to buy? ")
# items = item.capitalize()
# price = float(input("What is the price of that item? "))
# quantity = int(input("Enter the qusntity of items that you are buying: "))

# total_price = price * quantity

# print(f"The total price for {items} is : {total_price}")


# a madlibs game
# adjective1 = input("Enter an adjective (adjective is description of something): ").capitalize
# noun1 = input("Enter a noun (person, place, thing): ").capitalize
# adjective2 = input("Enter an adjective (adjective is description of something): ").capitalize
# verb1 = input("Enter a verb (action): ").capitalize
# adjective3 = input("Enter an adjective (adjective is description of something): ").capitalize()


# print(f"Today I went to a {adjective1} zoo.")
# print(f"In an exhibit, I saw a {noun1}.")
# print(f"{noun1} was {adjective2} and {verb1}.")
# print(f"I was {adjective3}!")