# iterables =  An object/collection that can return its elements one at a time, allowing it to be iterated over a              loop

# numbers = (1, 2, 3, 4, 5)
# for number in numbers:
#     print(number)
# fruits = {"apple", "orange", "banana", "cocout"}
# for fruit in fruits:
#     print(fruit)
# set cannot be reversed

# name = "John Doe"
# for character in name:
#     print(character)

# my_dic = {
#     "name" : "John Doe",
#     "B": 3,
#     "A": 2,
# }
# for key, value in my_dic.items():
#     print(f"{key}: {value}")


def day_of_week(day):
    match day:
        case 1:
            return "It is Sunday"
        case 2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5:
            return "It is Thursday"
        case 6:
            return "It is Friday"
        case 7:
            return "It is Saturday"
        case _:
            return "Not a valid day"
    
print(day_of_week(4))