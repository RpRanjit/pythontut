# def create_name(first, last):
#     first_name = first
#     last_name = last
#     return first_name + " " + last_name
# name = create_name("Hello", "Sugarpants")
# print(name)

#default arguments = A default value for certain parameters 
#                    default is used when that argument is  omitted
#                    make your function more flexible, reduces # of arguments
#                    1. positional, 2. Default, 3. keyword, 4. arbitary

#keywords arguments = an arguments preseded by an identifier
#                     helpswith readability
#                     order of arguments doesn't matter

# def hello(greetings, title, f_name, l_name):
#     print(f"{greetings} {title}{f_name} {l_name}")
# hello(title = "Mr.", l_name = "Doe", f_name = "John", greetings = "Hello")

# Arbitary arguments
# *args    = allow you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments
#            * unpacking operator

# for *args

# def add(*nums):
#     total = 0
#     for num in nums:
#         total += num
#     return total
# print(add(1,4,5,2,3,4,5,5,5))

# for **kwargs

# def print_address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# print_address(street = "123 Fake St.",
#               city = "Detroit", 
#               state = "MI", 
#               zip = "54321")



def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')}")
    print(f"{kwargs.get('state')}")
    print(f"{kwargs.get('zip')}")

shipping_label("Mr.", "John", "Doe",
                street = "123 Fake St.",
                city = "Detroit", 
                state = "MI", 
                zip = "54321")