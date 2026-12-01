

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
    
    @abstractmethod
    def area(self):
        pass 


class Circle(Shape):
    def __init__(self):
        self.__radius = float(input("Enter the radius here : "))

    
    def area(self):
        return math.pi*(self.__radius**2)
    
    def draw(self):
        t = turtle.Turtle()
        t.circle(self.__radius)
        