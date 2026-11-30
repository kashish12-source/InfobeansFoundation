# 4. Vehicle Parking Fee System
# Problem Statement

# Parking fees vary by vehicle type.

# Create:

# abstract class Vehicle

# Child classes:

# Bike
# Car
# Bus

# Rules:

# Bike → ₹10/hour
# Car → ₹30/hour
# Bus → ₹50/hour

from abc import ABC ,abstractmethod

class Parking(ABC):
    @abstractmethod
    def charge(self):
        pass 

class Bike(Parking):
    def __init__(self):
        print("For bike parking")

        self.__time = int(input("Enter the no. of hours here : "))

    def charge(self):
        return self.__time *10
    
    def __str__(self):
        return f"the charges for {self.__time} hours is : {self.charge()}"


class Car(Parking):
    def __init__(self):
        print("For car parking")

        self.__time = int(input("Enter the no. of hours here : "))

    def charge(self):
        return self.__time *10
    
    def __str__(self):
        return f"the charges for {self.__time} hours is : {self.charge()}"
        

class Bus(Parking):
    def __init__(self):
        print("For bus parking")

        self.__time = int(input("Enter the no. of hours here : "))

    def charge(self):
        return self.__time *10
    
    def __str__(self):
        return f"the charges for {self.__time} hours is : {self.charge()}"
        
