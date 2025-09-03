# principle = 0
# time = 0
# rate = 0
# while principle <= 0:
#     principle = float(input("Enter the amount of princlple: "))
#     if principle <= 0:
#         print("Principle should be greater than 0.")
# while rate <= 0:
#     rate = float(input("Enter the rate of interest: "))
#     if rate <= 0:
#         print("Rate should be greater than 0.")
# while time <= 0:
#     time = float(input("Enter the time in year: "))
#     if time <= 0:
#         print("Time should be greater than 0.")
# total = principle * pow((1 + rate / 100), time)
# print(f"Balance after {time} year/s: ${total:.2f}")

# for loop
# for x in range(1, 21):
#     if x==13:
#         continue
#     else:
#         print(x)


import time


# my_time = int(input("Enter the time in seconds: "))

# for x in range(my_time, 0, -1):
#    print(x)
#    time.sleep(1)
# print("Time's up!")

# my_time = int(input("Enter the time in seconds: "))

# for x in range(my_time, 0, -1):
#     second = x % 60
#     minutes = int(x / 60) % 60
#     hours = int(x /3600) % 60
#     print(f"{hours:02}:{minutes:02}:{second:02}")
#     time.sleep(1)
# print("Time's Up!")

# nested loop
for x in range(3):
    for y in range(1, 10):
        print(y, end = "")
    print("")

# rows =int(input("Enter the # of rows: "))
# columns =int(input("Enter the # of columns: "))
# symbol = input("Enter any symbol: ")

# for x in range(rows):
#     for x in range(columns):
#         print(symbol, end="")
#     print()
