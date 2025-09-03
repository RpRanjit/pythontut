# super() = Function used in a child class to call methods from a parent class (superclass).
#            Allows you to extend the functionlly of the inherited methods


class Shapes:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else "not filled"}")
        
    

class Circle(Shapes):
    def __init__(self,color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        print(f"The area of circle is: {3.14 * self.radius * self.radius}")
    
class Square(Shapes):
    def __init__(self, color, is_filled, length):
        super().__init__(color, is_filled)        
        self.length = length

    def describe(self):
        super().describe()
        print(f"The area of square is: {self.length * self.length}")

class Triangle(Shapes):
    def __init__(self, color, is_filled, length, height):
        super().__init__(color, is_filled)        
        self.length = length
        self.height = height

    def describe(self):
        print(f"The area of triangle is: {1/2 * self.length * self.height}")


circle = Circle("red", True, 5)
square = Square("blue", False, 6)
triangle = Triangle("yellow", True, 5, 6)
print(circle.radius)
print(f"radius is: {circle.radius}cm")
print(f"length is: {square.length}cm")
print(f"length and height is: {triangle.length}cm and {triangle.height}cm")
        
circle.describe()
square.describe()
triangle.describe()