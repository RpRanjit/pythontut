# my_fruit = ["Apple", "Orange", "Banana", "Pears"]
# for fruit in my_fruit:
#     print(fruit)
# for i in range(1,3):
#     print(i)

# my_person = {"name" : "John", "age" : 17, "location": "Newyork"}

# for key in my_person:
#     print(f"{key} : {my_person[key]}")

# for key , value in my_person.items():
#     print(f"{key}: {value}")

# unpacking process

# numbers = (1, 2, 3, 4)
# (a, b, *c) =numbers
# print(a)
# print(b)
# print(c)

# print(d)

# name =input("Enter your name: ")
# a,*b = name
# print(f"First letter of your name is {a}")

# for last letter
# c, *d, e = name
# print(f"First letter of your name is {e}")
# in above we only need the e varible but a and *d are useless and called garbage valve which will occupy some memory so use _ / underscore  instead of it
# a,*_ = name
# print(f"First letter of your name is {a}")

# a= [ "name", "age", "roll"]
# b= ["John", 12, 21]

# for name , value in zip(a, b):
#     print(f"{name} is {value} years old")

# while loop
# count = 0
# while count < 5:
#     print(count)
#     count += 1

my_dic = {"name":"John", "age": 23, "location": "Newzealand"}
a, *b = my_dic.items()
print(b)