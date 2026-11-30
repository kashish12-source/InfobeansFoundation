# 5. Online Shopping Discount System
# Problem Statement

# Different customer types receive different discounts.

# Create:

# abstract class Customer

# Child:

# RegularCustomer
# PremiumCustomer
# VIPCustomer

# Rules:

# Regular → 5%
# Premium → 10%
# VIP → 20%


from abc import ABC, abstractmethod
class Customer(ABC):
    @abstractmethod
    def calculate_discount(self):
        pass 

class RegularCustomer(Customer):
    def __init__(self):
        print("For regular customer ")
        self.__price = float(input("Enter the price here :  "))
        print()
    def calculate_discount(self):
        final = self.__price -(self.__price*(5/100))
        return final 

    def __str__(self):
        return f"The final price after applying discount is : {self.calculate_discount()}"


class PremiumCustomer(Customer):
    def __init__(self):
        print("For premium customer ")
        self.__price = float(input("Enter the price here :  "))
        print()

    def calculate_discount(self):
        final = self.__price -(self.__price*(10/100))
        return final 

    def __str__(self):
        return f"The final price after applying discount is : {self.calculate_discount()}"

class VipCustomer(Customer):
    def __init__(self):
        print("For Vip customer ")
        self.__price = float(input("Enter the price here :  "))
        print()
    def calculate_discount(self):
        final = self.__price -(self.__price*(20/100))
        return final 

    def __str__(self):
        return f"The final price after applying discount is : {self.calculate_discount()}"
