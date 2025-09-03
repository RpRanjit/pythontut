# def greet(name=None):
#     if name is None:
#         print("Hello, World")
#     else:
#         print(f"Hello, {name}!")

# greet(9)

# def print_message(message):
#     print(message)
# result =print_message("Hello!")
# print(result)
item_list = (1, 2, 3, 4)
def find_items(item_list, target):
    for item in item_list:
        if item == target:
            return print(item)
    return None
find_items(item_list, 1)
