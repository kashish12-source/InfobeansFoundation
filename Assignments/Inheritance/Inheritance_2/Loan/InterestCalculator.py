# 10. Loan Interest Calculator
# Problem Statement

# Banks offer different interest rates.

# Create:

# abstract class Loan

# Child:

    # HomeLoan
    # CarLoan
    # EducationLoan
    # Formula

# Interest=
# 100
# P×R×T
	
from abc import ABC , abstractmethod
class Loan(ABC):
    @abstractmethod
    def intrest(self):
        pass

class HomeLoan(Loan):
    def __init__(self):
        self.__amount = float(input("Enter the amount of home loan here : "))
        
    
    def intrest(self):
        intrest_amount = self.__amount *0.08

        return intrest_amount
    def __str__(self):
        return f"You have to pay {self.intrest()} if you tak a loan of {self.__amount}"

class CarLoan(Loan):
    def __init__(self):
        self.__amount = float(input("Enter the amount of car loan here : "))
        
    
    def intrest(self):
        intrest_amount = self.__amount*0.12

        return intrest_amount
    def __str__(self):
        return f"You have to pay {self.intrest()} if you tak a loan of {self.__amount}"

class EducationLoan(Loan):
    def __init__(self):
        self.__amount = float(input("Enter the amount of Education loan here : "))
        print("Press 1 for abroad education Loan  \nPress 2 for india education Loan")
        self.__choice = int(input("Enter you choice here : "))
    
    
    def intrest(self):
        intrest_choice = None
        if self.__choice ==1:
            intrest_amount = self.__amount *0.12
        elif self.__choice == 2:
            intrest_amount = self.__amount *0.14
        else:
            print("Enter a valid choice")

        return intrest_amount
    def __str__(self):
        return f"You have to pay {self.intrest()} if you tak a loan of {self.__amount}"

        
    