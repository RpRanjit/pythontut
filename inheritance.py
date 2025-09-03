from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(Self):
        pass
class Dog(Animal):
    def make_sound(self):
        return "WOOF!"
class Cat(Animal):
    def make_sound(self):
        return "Meow!"
class Hybrid(Dog, Cat):
    def make_sound(self):
        # return "non anbigious sound"
        pass
    
animals = [Dog(), Cat(), Hybrid()]
for animal in animals:
    print(animal.make_sound())


# for single inheritance

# class vehicle:
#     def __init__(self, brand):
#         self.brand = brand
# class Car(vehicle):
#     def display_brand(self):
#         return f"Brand: {self.brand}"
# car = Car("Toyota")
# print(car.display_brand())

# for multiple inheritance
# class Engine:
#     def start(self):
#         return "Engine Started"
# class Radio:
#     def play_music(self):
#         return "Music Playing"
# class Car(Engine, Radio):
#     def __init__(self, make):
#         self.make = make

# car = Car("Toyota")
# print(car.start())
# print(car.play_music())


# Multi-level inheritance 
# class Person:
#     def __init__(self, name):
#         self.name = name
# class Employee(Person):
#     def __init__(self, name, employee_id):
#         super().__init__(name)
#         self.employee_id = employee_id
# class Manager(Employee):
#     def __init__(self, name, employee_id, department):
#         super().__init__(name, employee_id)
#         self.department = department
# manager = Manager("Alice", "E123", "Sales")
# print(manager.name)
# print(manager.employee_id)
# print(manager.department)


# hierarchical Inheritance
class Shape:
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        import math
        return math.pi * (self.radius**2)
class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side
    
circle = Circle(5)
square = Square(4)
print(circle.area())
print(square.area())