# list = [] ordered and changed. Duplicates ok
# fruits = ["Apple", "Orange", "Banana", "coconut"]
# print(fruits)
# print(fruits[3])
# print(fruits[::2])
# print(fruits[::-1])

# for fruit in fruits:
#     print(fruit)

# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))
# print("Apple" in fruits)

# fruits[0] = "pineapple"
# for fruit in fruits:
#     print(fruit)

# fruits.append("pears")
# print(fruits)

# fruits.remove("pears")
# print(fruits)

# fruits.insert(0, "pears")

# fruits.sort()
# print(fruits)

# fruits.reverse()
# print(fruits)

# fruits.clear()
# print(fruits.index("Orange"))

# print(fruits.count("Apple"))
# print(fruits)


# for set = {} ordered and immutable, but Add/Remove OK. No duplicates
#very useful when we work with constants like colors, country name etc

# fruits = { "apple", "orange", "banana","coconut"}

# fruits.add("papya")
# fruits.remove("papya")
# fruits.pop()
# fruits.clear()


# for tuples = () ordered and unchangable. Duplicate Ok, faster
# fruits = ("apple", "orange", "banana","coconut")
# we can use len, (banana in fruits), index 
# print(fruits.index("apple"))
# print(fruits.count("apple"))

# for fruit in fruits:
#   print(fruit)




# for cart
# foods = []
# prices = []
# total = 0

# while True:
#     food = input("Enter a food to buy (q to quit): ")
#     if food.lower() == "q":
#         break
#     else:
#         foods.append(food)
#         price = float(input(f"Enter the price of {food} per item: $"))
#         prices.append(price)

# print("------ Your Cart ------")
# for food in foods:
#    print(food, end=" ")
# print()
# for price in prices:
#     print(price, end=" ")   
#     total += price
# print()
# print(f"The total price of these food id : ${total}")


# for 2D 
# fruits = ["apple", "banana", "pineapple", "coconut"]
# vegetabls = ["carrot", "peas", "spinage"]
# meats = ["chicken", "fish", "turkey", "beef"]

# grocerries = [fruits, vegetabls, meats]
# # print(grocerries)

# for foods in grocerries:
#     for food in foods:
#         print(food, end=" ")
#     print()

# for a calculator design
# first_row =(1, 2, 3)
# second_row =(4, 5, 6)
# third_row =(7, 8, 9)
# fourth_row =("*", 0, "#")

# num_pad = (first_row, second_row, third_row, fourth_row)


# for row in num_pad:
#     for column in row:
#         print(column,end=" ")
#     print()


# for quiz

# questions = ("How many elements are there in periodic table? ",
#             "Which animal klays the largest egs? ", 
#             "What is the most abundant gas in Earth's atmosphere? ", 
#             "How many bones are there in human body? ", 
#             "Which planet is the hottest in the solar system? ")

# options = (("A. 117", "B. 115 ", "C. 116 ", "D. 118 "),
#            ("A. Whale", "B. Elephant", "C. Ostrich", "D. Crocodile"), 
#            ("A. Hydrogen", "B. Nitrogen", "C. Oxygen", "D. Carbondioxide"), 
#            ("A. 300", "B. 206", "C. 200", "D. 118"), 
#            ("A. Venus", "B. Earth", "C. Mars", "D. Mercury"))

# answers = ("D", 
#            "C", 
#            "B", 
#            "B", 
#            "A")

# guesses =[]
# score = 0
# question_num = 0

# for question in questions:
#     print("-------------------------------------")
#     print(question)
#     for option in options[question_num]:
#         print(option)

#     guess = input("Enter (A, B, C, D) for answer: ").upper()
#     guesses.append(guess)
    
#     if guess == answers[question_num]:
#         print("Correct!-------")
#         score += 1
#     else:
#         print("Incorrect!-------")
#         print(f"{answers[question_num]} is the correct answer.")
#     question_num += 1

# print("-------------------------------")
# print("---------FOR RESULT------------")
# print("-------------------------------")
# print(f"Your score is {score} out of 5")

# print("answers", end= " ")
# for answer in answers:
#     print(answer, end=" ")
# print()
# print("guesses", end= " ")
# for guess in guesses:
#     print(guess, end=" ")
