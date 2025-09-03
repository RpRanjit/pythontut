#Membership Operators = used to test whether a value or variable is found in a sequence                             #                       (string, list, tuple, set or dictionary)
#                       in
#                       not in

# word = "Orange"
# letter = input("Enter a character: ")
# if letter not in word:
#     print(f"{letter} is not in the word")
# else:
#     print(f"There is {letter} in word")

# fruits = {"apple", "orange", "papaya", "mango"}
# guessing = input("Guess a fruit: ")
# if guessing in fruits:
#     print(f"{guessing} is available in fruits set")
# else:
#     print(f"{guessing} is not available in fruits set")


# my_dic = {
#     "name": "A",
#     "B": 2,
#     "C": 3,
#     "D": 4 
# }
# key = input("Enter a key: ")
# if key in my_dic:
#     print(f"{key} is present in my_dic")
# else:
#     print(f"{key} is not present in my_dic")


# value = input("Enter a key: ")
# if value in my_dic.values():
#     print(f"{value} is present in my_dic")
# else:
#     print(f"{value} is not present in my_dic")

# email = "123rightgmail.com"
# if "@" in email and "." in email:
#     print("valid email")
# else:
#     print("Invalid email")


# list comprehension = A concise way to create a list in Python
#                      Compact and easier to read than traditional loops
#                      [expression for value in iterable if condition]

# doubles = []

# for x in range(1, 11):
#     doubles.append(x * 2)
# print(doubles)

# alternative list comprehension

# doubles = [x*2 for x in range(1, 11)]
# triples = [y * 3 for y in range(1, 11)]
# squares = [z * z for z in range(1, 11)]
# print(squares)

# fruits = ["apple", "orange", "banana", "coconut"]
# fruits = [fruit.upper() for fruit in fruits]
# print(fruits)

# numbers = [1, -2, 3, -4, 5, -6]
# positive_num = [number for number in numbers if number >= 0]

# negative_num = [number for number in numbers if number < 0]
# print(positive_num)
# print(negative_num)

grades = [ 85, 42, 79, 80, 93, 30]
passing_grade =[grade for grade in grades if grade >=60]
print(passing_grade)