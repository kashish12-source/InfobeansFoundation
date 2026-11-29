# 3. Electricity Bill Generator
# Problem Statement

# Electricity bills are calculated differently for:

# Residential users
# Commercial users
# Industrial users

# Create abstract class ElectricityBill.

# Rules

# Residential:

# Bill=Units×5

# Commercial:

# Bill=Units×8

# Industrial:

# Bill=Units×12

# Concepts
# Runtime polymorphism
# Real-world billing logic

from abc import ABC ,abstractmethod

class Electricity(ABC):
    @abstractmethod
    def calculate_bill(self):
        pass 

class Residential(Electricity):
    def __init__(self):
        print("For the residential users \n")
        self.__units = float(input("Enter the no. of units used here : "))

    def calculate_bill(self):
        return self.__units * 5
    
    def __str__(self):
        return f"\nThe final bill is : {self.calculate_bill()}\n============================================================================\n"

class Commercial(Electricity):
    def __init__(self):
        print("For the Commercial users \n")
        self.__units = float(input("Enter the no. of units used here : "))

    def calculate_bill(self):
        return self.__units * 8
    
    def __str__(self):
        return f"\nThe final bill is : {self.calculate_bill()}\n===============================================================================\n"
    
    
class Industrial(Electricity):
    def __init__(self):
        print("For the industrial users \n")
        self.__units = float(input("Enter the no. of units used here : "))

    def calculate_bill(self):
        return self.__units * 12
    
    def __str__(self):
        return f"\nThe final bill is : {self.calculate_bill()}\n=================================================================================\n"