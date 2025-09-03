# Guessing game

# import random
 
# def guessnum():
#     rand_num = random.randint(1, 100)
#     print(rand_num)
    
#     num = int(input("Guess any number between 1 to 100: "))
#     distance = rand_num - num
#     if( num < 1 or num > 100):
#         print(f"The number {num} you entered isn't valid. Please choose between 1 to 100")
#     else:
#         if(distance == 0):
#             print("Congrasulation! You have guess right number")
#         elif(distance > 20):
#             print("Too Low")
#         elif(distance < -10):
#             print("Too High")
#         elif( distance < 20 and distance > -10):
#             print("You are close")
            
# guessnum()



# FizzBuzz game
# random_num = random.randint(1, 100)
# print(random_num)
# def guesstype():
#     if(random_num % 3 == 0):
#         print("Fizz")
#     elif(random_num % 5 ==0):
#         print("Buzz")
#     elif(random_num % 3 == 0 and random_num % 5 ==0):
#         print("FizzBuzz")
#     else:
#         print(f"{random_num} is not divisible by neither 3 nor 5")

# guesstype()

# for num in range(1, 101):
#   string = ""
#   if num % 3 == 0:
#       string= string + "Fizz"
#   if num % 5 == 0:
#       string=string + "Buzz"
#   if num % 3 != 0 and num % 5 != 0:
#       string= string + str(num)
# print(string)


# leap year checker

# def leap_year_checker():
#     year = int(input("Enter a year: "))
#     if(year % 4 == 0):
#       print("Let's check if the year is leap or not ")
#       if( year % 100 != 0 or year % 400 ==0):
#        print(f"{year} is a leap year.")
#       else:
#        print(f"{year} isn't a leap year.")

# leap_year_checker()