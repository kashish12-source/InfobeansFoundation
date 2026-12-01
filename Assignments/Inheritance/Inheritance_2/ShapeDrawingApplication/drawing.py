

# 11. Shape Drawing Application
# Problem Statement

# A drawing app supports multiple shapes.

# Create abstract class Shape.

# Child:

# Circle
# Rectangle
# Triangle

# Each implements:

# draw()
# area()

from abc import ABC , abstractmethod
import math
import turtle
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass 
    
 

class Circle(Shape):
    def __init__(self):
        self.__radius = float(input("Enter the radius here : "))

    
    
    def draw(self):
        t = turtle.Turtle()
        t.circle(self.__radius)

class Triangle(Shape):
    def __init__(self):
        self.__side_1= int(input("Enter side 1 : "))

    def draw(self):
        t = turtle.Turtle()

        for _ in range(3):
            t.forward(self.__side_1)
            t.left(120)



class Hexagon(Shape):
    def __init__(self):
        self.__side = int(input("Enter the side length of hexagon : "))

    def draw(self):
        t = turtle.Turtle()
        for _ in range(6):
            t.forward(self.__side)
            t.left(60)