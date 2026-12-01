# 8. Salary Tax Calculator
# Problem Statement

# Tax calculation differs by employee category.

# Create:

# abstract class TaxPayer

# Child:

# GovernmentEmployee
# PrivateEmployee
# Freelancer

from abc import ABC,abstractmethod

class ITR(ABC):
    @abstractmethod
    def calculate_tax(self):
        pass 

class GovernmentEmployee(ITR):
    def __init__(self):
        print("Enter your details here : ")
        self.__name = input("Enter your name here : ")
        self.__age = int(input("Enter your age here : "))
        self.__salary = float(input("Enter the salary in lakhs per annum  : "))
        

    def calculate_tax(self):
        value = self.__salary/100000

        if 4< value <=8:
            tax = value - (value*(5/100))
            return tax 
        elif 8 < value <=12:
            tax = value - (value*(10/100))
            return tax 
        elif 12 < value <=16:
            tax = value - (value*(15/100))
            return tax
        elif 16 < value <=20:
            tax = value - (value*(20/100))
            return tax
        elif 20 < value <=24:
            tax = value - (value*(25/100))
            return tax
        elif value >=24:
            tax = value - (value*(30/100))
            return tax
    def add_to_file(self):
        return {
            "category":"Government Employee",
            "name": self.__name,
            "aeg":self.__age,
            "salary_lakhs" : self.__salary,
            "tax": self.calculate_tax()

        }


class PrivateEmployee(ITR):
    def __init__(self):
        print("Enter your details here : ")
        self.__name = input("Enter your name here : ")
        self.__age = int(input("Enter your age here : "))
        self.__salary = float(input("Enter the salary in lakhs per annum  : "))
        

    def calculate_tax(self):
        value = self.__salary/100000

        if 4< value <=8:
            tax = value - (value*(5/100))
            return tax 
        elif 8 < value <=12:
            tax = value - (value*(10/100))
            return tax 
        elif 12 < value <=16:
            tax = value - (value*(15/100))
            return tax
        elif 16 < value <=20:
            tax = value - (value*(20/100))
            return tax
        elif 20 < value <=24:
            tax = value - (value*(25/100))
            return tax
        elif value >=24:
            tax = value - (value*(30/100))
            return tax
    def add_to_file(self):
        return {
            "category":"Private Employee",
            "name": self.__name,
            "aeg":self.__age,
            "salary_lakhs" : self.__salary,
            "tax": self.calculate_tax()
            
        }


class FreeLancer(ITR):
    def __init__(self):
        print("Enter your details here : ")
        self.__name = input("Enter your name here : ")
        self.__age = int(input("Enter your age here : "))
        self.__salary = float(input("Enter the salary in lakhs per annum  : "))
        

    def calculate_tax(self):
        value = self.__salary

        if 4< value <=8:
            tax = value - (value*(5/100))
            return tax 
        elif 8 < value <=12:
            tax = value - (value*(10/100))
            return tax 
        elif 12 < value <=16:
            tax = value - (value*(15/100))
            return tax
        elif 16 < value <=20:
            tax = value - (value*(20/100))
            return tax
        elif 20 < value <=24:
            tax = value - (value*(25/100))
            return tax
        elif value >=24:
            tax = value - (value*(30/100))
            return tax
        else:
            return 0
    def add_to_file(self):
        return {
            "category":"Freelancer",
            "name": self.__name,
            "aeg":self.__age,
            "salary_lakhs" : self.__salary,
            "tax": self.calculate_tax()
            
        }
