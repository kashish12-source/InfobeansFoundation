# 19. Courier Service Pricing
# Problem Statement

# Pricing depends on package type.

# Create:

# abstract class Courier

# Child:

# NormalCourier
# ExpressCourier
# SameDayCourier

available_places = {"pune" : 230,"mumbai" : 130 ,"delhi" : 150,"chennai" : 450,"goa" :700,"shrinagar" : 560,"punjab" : 900}


import time
from abc import ABC,abstractmethod

class Courier(ABC):
    @abstractmethod
    def manage_courier(self):
        pass 

class NormalCourier(Courier):
    def __init__(self,departure,destination):
        self.__departure = departure
        self.__destination = destination
        self.__price = 17
    def manage_courier(self):
        
        if (self.__departure and self.__destination) in available_places:
            if available_places[self.__departure]>available_places[self.__destination]:
                distance = available_places[self.__departure] - available_places[self.__destination]
            else:
                distance = available_places[self.__destination] -available_places[self.__departure]

            print("The probuct is ready for departure ")
            print(f"The bill is : {(distance *self.__price)}")

            time.sleep(15)
            print("The product is reached  ")
        else:
            print("Destination not available ")


class ExpressCourier(Courier):
    def __init__(self,departure,destination):
        self.__departure = departure
        self.__destination = destination
        self.__price = 50
    def manage_courier(self):
        if available_places[self.__departure]>available_places[self.__destination]:
                distance = available_places[self.__departure] - available_places[self.__destination]
        else:
            distance = available_places[self.__destination] -available_places[self.__departure]
        if (self.__departure and self.__destination) in available_places:
            print("The probuct is ready for departure ")
            print(f"Your bill is : {distance*self.__price}")

            time.sleep(5)
            print("The product is reached  ")
        else:
            print("Destination not available ")

class SameDayCourier(Courier):
    def __init__(self,departure,destination):
        self.__departure = departure
        self.__destination = destination
        self.__price= 100
    def manage_courier(self):
        if available_places[self.__departure]>available_places[self.__destination]:
                distance = available_places[self.__departure] - available_places[self.__destination]
        else:
            distance = available_places[self.__destination] -available_places[self.__departure]
        if (self.__departure and self.__destination) in available_places:
            
            print("The probuct is ready for departure ")
            print(f"Your bill is : {distance* self.__price}")
            time.sleep(5)
            print("The product is reached  ")
        else:
            print("Destination not available ")


n = NormalCourier("pune","goa")
n.manage_courier()
e = ExpressCourier("mumbai","goa")
e.manage_courier()
s = SameDayCourier("delhi","goa")
s.manage_courier()