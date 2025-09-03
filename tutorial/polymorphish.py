# Polymorphish = Greek word that means to "have many forms or faces"
                # Poly = Many
#                 Morphe = Form

#                 Teo way to achieve polymorphish
#                 Inheritance =An object could be treated of the same type as a parent class
#                 "Duck Typing" = object must have necessary attributrs/methods

from abc import ABC, abstractmethod

# class Shape(ABC):

#     @abstractmethod
#     def area(self):
#         pass
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
    
#     def area(self):
#         return (f"Area of circle is {3.14 * self.radius ** 2}")
        
# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return (f"Area of square is: {self.side ** 2}")
        
# class Triangle(Shape):
#     def __init__(self, length, height):
#         self.length = length
#         self.height = height
    
#     def area(self):
#         return (f"Area of triangle is: {self.length * self.height * 0.5}")
# # let's add another class
# class Pizza(Circle):
#     # let's initisalize it
#     def __init__(self, topping, radius):
#         super().__init__(radius)
#         self.topping = topping


# shapes = [Circle(4), Square(5) , Triangle(5, 6), Pizza('pepperoni', 15)]
# for shape in shapes:
#     print(shape.area())



# duck typing = QAnother way to achieve polymorphism beside inheritance
#                Object must have the minimum necessary attributes/Methods
#                "If it looks like a duck and quacks like a duck, it must be a duck"


class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self): 
        print("MEOW!")

class Car():
    alive = False

    def speak(self):
        print("HONK!")

animals = [Dog(), Cat(), Car()]
for animal in animals:
    animal.speak()
    print(animal.alive)