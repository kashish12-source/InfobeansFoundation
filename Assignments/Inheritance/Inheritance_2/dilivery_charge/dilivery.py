# 2. Delivery Charge Calculator
# Problem Statement

# A delivery company calculates delivery charges differently.

# Create:

# abstract class Delivery

# Child classes:

# BikeDelivery
# TruckDelivery
# DroneDelivery

# Rules:

# Bike → ₹5/km
# Truck → ₹15/km
# Drone → ₹20/km
# Input Example

# Distance = 10 km

# Expected Output
# Bike Delivery Charge = 50
# Truck Delivery Charge = 150


from abc import ABC, abstractmethod

class Delivery(ABC):
    @abstractmethod
    def charges(self):
        pass 

   

class BikeDelivery(Delivery):
    def __init__(self):
        self.__distance = 20 
    
    def charges(self):
        return self.__distance *5

    def __str__(self):
        return f"Current Charges are : {self.charges()}"

    def __repr__(self):
        return self.__str__()
        


class TruckDelivery(Delivery):
    def __init__(self):
        self.__distance = 20

    def charges(self):
        return self.__distance*15
    
    def __str__(self):
        return f"Current Charges are : {self.charges()}"

    def __repr__(self):
        return self.__str__()
        



class DroneDelivery(Delivery):
    def __init__(self):
        self.__distance = 20

    def charges(self):
        return self.__distance*20

    def __str__(self):
        return f"Current Charges are : {self.charges()}"

    def __repr__(self):
        return self.__str__()


