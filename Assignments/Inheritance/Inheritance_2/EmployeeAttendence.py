# 14. Employee Attendance Tracker
# Problem Statement

# Attendance calculation differs.

# Create:

# abstract class Employee

# Child:

# FullTimeEmployee
# PartTimeEmployee


from abc import ABC , abstractmethod
class Employee(ABC):
    @abstractmethod
    def calculate(self):
        pass 


class FullTimeEmployee(Employee):
    def __init__(self,half_day,holiday):
        
        self.__half_day = half_day
        self.__holiday = holiday
    
    def calculate(self):
        total_holiday=self.__holiday
        if self.__half_day%2==0 and self.__half_day!=0:
            total_holiday+=self.__half_day//2
        else:
            total_holiday += self.__half_day/2
        total_working = 26 - total_holiday
        print(f"Total working days is : {total_working}")



class PartTimeEmployee(Employee):
    def __init__(self,holiday):
        self.__holiday = holiday
    
    def calculate(self):
        total_working = 26 -self.__holiday
        print(f"Total working days is : {total_working}")

f = FullTimeEmployee(5,2)
p = PartTimeEmployee(3)
f.calculate()
p.calculate()
