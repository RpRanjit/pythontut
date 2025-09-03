from script1 import *
def favorite_drim(drink):
    print(f"Your favorite drink is {drink}")

def main():
    print("This is script2")
    favorite_food("sushi")
    favorite_drim("Coffee")
    print("Good Bye")

if __name__ == "__main__":
    main()