# Inheritance = Allows a class to inherit attributes and method from another class
#                Helps with code reuasibility and extensibility
#                class Child(Parent)

# class Animal:

#     def __init__(self, name):
#         self.name = name
#         self.is_alive = True

#     def eat(self):
#         print(f"{self.name} is eating.")

#     def sleep(self):
#         print(f"{self.name} is sleeping.")


# class Dog(Animal):
#     def speak(self):
#         print("Woof!")
# class Cat(Animal):
#     def speak(self):
#         print("Meow!")
# class Mouse(Animal):
#     def speak(self):
#         print("Sqeek!")

# dog = Dog("Scooby")
# cat = Cat("Tom")
# mouse = Mouse("Jerry")

# print(mouse.name)
# print(mouse.is_alive)
# mouse.eat()
# mouse.sleep()
# mouse.speak()





# multiple inheritance = inherit from more than one parent class C(A,B)
# multiLevel inheritance = inherit from a parent which inherits from another parent 
                        # C(B) < B(A) <A

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"This {self.name}  is eating.")

    def sleep(self):
        print(f"This {self.name}  is sleeping.")

class Prey(Animal):
    def flee(self):
        print(f"This {self.name} is fleeing.")

class Predator(Animal):
    def hunt(self):
        print(f"This {self.name}  is hunting.")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit("Bucks")
hawk = Hawk("Yony")
fish = Fish("pony")

rabbit.flee()
hawk.hunt()
fish.flee()
fish.hunt()
rabbit.eat()
hawk.sleep()