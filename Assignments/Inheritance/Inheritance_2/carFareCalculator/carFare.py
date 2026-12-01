# 7. Cab Fare Calculator
# Problem Statement

# Cab fares differ based on ride type.

# Create:

# abstract class Ride

# Child:

# MiniRide
# SedanRide
# SUVRide

# Rules:

# Mini → ₹10/km
# Sedan → ₹15/km
# SUV → ₹20/km

from abc import ABC , abstractmethod
class CarFare(ABC):
    @abstractmethod
    def fare_calculator(self):
        pass 


class MiniRide(CarFare):
    def __init__(self):
        self.__distance = float(input("Enter the distance you want to travle with MINI ride : "))
    
    def fare_calculator(self):
        total = self.__distance*10
        return total
# we have to override the str method because in python it doe'nt know that what we want to see from the object so it simply returns the memory address of that object and it internally calls the str while returning it so we have to override the str method to get the output according to our need and requirements and that is the reason we have to define the str method in the class itself to get the output accordingly 
    def __str__(self):
        return f"The fare of the ride is which covers a distance of {self.__distance} km is {self.fare_calculator()}/km"

class SedanRide(CarFare):
    def __init__(self):
        self.__distance = float(input("Enter the distance you want to travle with Sedan ride : "))
    
    def fare_calculator(self):
        total = self.__distance*15
        return total

    def __str__(self):
        return f"The fare of the ride is which covers a distance of {self.__distance} km is {self.fare_calculator()}/km"

class SUVRide(CarFare):
    def __init__(self):
        self.__distance = float(input("Enter the distance you want to travle with SUV ride : "))
    
    def fare_calculator(self):
        total = self.__distance*20
        return total

    def __str__(self):
        return f"The fare of the ride is which covers a distance of {self.__distance} km is {self.fare_calculator()}/km"

