# 16. Hospital Billing System
# Problem Statement

# Hospital charges differ by patient type.

# Create:

# abstract class Patient

# Child:

# GeneralPatient
# ICUPatient
# EmergencyPatient
from abc import ABC,abstractmethod

class Paitent(ABC):
    @abstractmethod
    def calculate_bill(self):
        pass 

class GeneralPatient(Paitent):
    def __init__(self,admitted_days,machine_charges,doctor_charges):
        self.__admitted_days= admitted_days
        self.__machine_charges = machine_charges
        self.__doctor_charges = doctor_charges
    
    def calculate_bill(self):
        total = (self.__admitted_days *3000) + self.__machine_charges+self.__doctor_charges
        print(f"Your total bill is : {total}")
        gst = total *0.18
        print(f"The GST charges is : {gst}")
        print(f"The final bill is : {total + gst}")

class ICUPatient(Paitent):
    def __init__(self,admitted_days,machine_charges,doctor_charges):
        self.__admitted_days= admitted_days
        self.__machine_charges = machine_charges
        self.__doctor_charges = doctor_charges
    
    def calculate_bill(self):
        total = (self.__admitted_days *5000) + self.__machine_charges+self.__doctor_charges
        print(f"Your total bill is : {total}")
        gst = total *0.05
        print(f"The GST charges is : {gst}")
        print(f"The final bill is : {total + gst}")
class EmergencyPatient(Paitent):
    def __init__(self,admitted_days,machine_charges,doctor_charges):
        self.__admitted_days= admitted_days
        self.__machine_charges = machine_charges
        self.__doctor_charges = doctor_charges
    
    def calculate_bill(self):
        total = (self.__admitted_days *1000) + self.__machine_charges+self.__doctor_charges
        print(f"Your total bill is : {total}")
        # gst = total 
        # print(f"The GST charges is : {gst}")
        print(f"The final bill is : {total}")

print("==============General Patient================")
g = GeneralPatient(4,50000,30000)
g.calculate_bill()
print("\n==============ICU patient===================")
i = ICUPatient(5,23000,5300)
i.calculate_bill()
print("\n===============Emergency Patient=============")
e = EmergencyPatient(7,20000,50000)
e.calculate_bill()
