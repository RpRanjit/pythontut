# exception
# n=10
# try:
#     res = n / 0
# except ZeroDivisionError:
#     print("Can't be divided by zero!")


# for error
# print("Hello world" ---#missing closing parameter

# try:
#     n = 0
#     res = 100 / n
# except ZeroDivisionError:
#     print("You can't divide by zero.")
# except ValueError:
#     print("Enter a valid number")
# else:
#     print("Result is", res)
# finally:
#     print("Execution complete.")

# a = int(input("Enter a numenator: "))
# b = int(input("Enter a denumenator: "))
# try:
#     res = a / b
# except ZeroDivisionError:
#     print("You can't divide by zero.")

#     print(f"Result is: {res}")

# def check_positive(number):
#     if number < 0:
#         raise ValueError("Enter a positive number")
#     return number
# check_positive(3)
import csv


total_age = 0
count = 0
with open ("student.csv") as file:
    lines = csv.reader(file)
    next(lines)
    for line in lines:
        total_age += int(line[1])
        count += 1
        
print("Average age:", round(total_age / count))