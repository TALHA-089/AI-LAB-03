from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * (self.radius ** 2)


class Cylinder(Shape):
    def __init__(self, radius, height):
        self.radius = radius
        self.height = height

    def calculate_area(self):
        return 2 * math.pi * self.radius * (self.radius + self.height)


if __name__ == "__main__":
    rect = Rectangle(10, 5)
    square = Square(4)
    circle = Circle(7)
    cylinder = Cylinder(3, 8)

    print(f"Rectangle Area: {rect.calculate_area()}")
    print(f"Square Area: {square.calculate_area()}")
    print(f"Circle Area: {circle.calculate_area():.2f}")
    print(f"Cylinder Area: {cylinder.calculate_area():.2f}")
