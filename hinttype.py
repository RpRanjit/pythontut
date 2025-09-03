# age: int = 25
# def greet(name: str) -> str:
#     return print(f"Hello {name}")
# greet("John")

# def add_number(x: int, y: int) -> int:
#     return x + y
# add = add_number(2, 5)
# print(add)

# for optional type or collections

from typing import Optional, List, Tuple
# def user_name(id: int) -> Optional[str]:
#     return None if id == 0 else "User"
def sum(*num :List[int]) -> int:
    return num

add = sum[2,3,4]

print(add)
# def get_name_and_age() -> Tuple[str, int]:
#     return ("ABC", 25)

# def factorial(i: int) -> int:
#     if not isinstance(i, int):
#         return None
#     if i < 0:
#         return None
#     if i == 0:
#         return 1
#     return i * factorial(i-1)
# print(factorial("John"))
