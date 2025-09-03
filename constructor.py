# class Human:
#     def __init__(self):
#         self.leg =2
#         self.arms =2
# bob = Human()
# print(bob.leg)

# 

# class Bug:
#     def __init__(self):
#         self.wings= 4
# class Human:
#     def __init__(self):
#         self.leg =2
#         self.arm = 2
#     def __str__(self):
#         return(f"Human have {self.leg} legs and {self.arm} arm.")
# bob=Human()
# tom =Bug()
# print(dir(tom))
# print(bob)
# print(tom.wings)

class Person:
    def __init__(self, name, age, profession):
        self.name =name
        self.age =age
        self.profession = profession
    def introduction(self):
        print(f"Hi, My name is {self.name}. I am {self.age}. I do {self.profession} for living.")

    def greet(self, other):
        print(f"Hi {other.name}, nice to meet you")

    def leave(self):
        print(f"{self.name} has left")

name = input("Enter your name: ")
age = int(input("Enter yor age: "))
profession = input("What is your profession? (ing)")
other = input(f"What is the name of other person that {name} greet? ")

person1 = Person(name, age, profession)
person1.introduction()
person1.leave()

# for greet
person2 = Person(other, 32, "singer")
person1.greet(person2)

