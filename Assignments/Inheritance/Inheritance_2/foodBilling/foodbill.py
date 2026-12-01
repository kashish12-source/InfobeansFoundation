# 9. Food Billing System
# Problem Statement

# Restaurants apply different GST percentages.

# Create:

# abstract class FoodItem

# Child:

# VegFood
# NonVegFood
# Beverage

# Rules:

# Veg → 5%
# NonVeg → 12%
# Beverage → 18%

from abc import ABC, abstractmethod

class FoodItems(ABC):
    @abstractmethod
    def calculate_gst(self):
        pass 


class VegFood(FoodItems):
    
    def __init__(self):
        self.__order = {}
        print("Food available : ")
        food_items = {
            1: ("Dal", 230),
            2: ("Rice", 140),
            3: ("Salad", 200),
            4: ("Raita", 150),
        }
        for key, (name, price) in food_items.items():
            print(f"Press {key} to order : {name} - ₹{price}")
        print("Press 0 when you have completed your order ")

        while True:
            choice = int(input("Enter your choice here : "))
            if choice == 0:
                break
            elif choice in food_items:
                name, price = food_items[choice]
                quantity = int(input("Enter the quantity here : "))
                self.__order[name] = self.__order.get(name, 0) + (quantity * price)
            else:
                print("Enter a valid choice ")
    def calculate_gst (self):
        __total =0
        for key in self.__order.values():
            __total+=key

        __gst = __total*0.05
        __final_bill = __total - __gst
        return __gst, __final_bill

    def __str__(self):
        gst ,final_bill = self.calculate_gst()

        return f"The gst of your total is : {gst}\nFinal bill is : {final_bill}"



class NonVeg(FoodItems):
    def __init__(self):
        self.__order = {}
        print("Food available : \n")
        food_items = {
            1: ("Chiken cury", 630),
            2: ("Biryani", 340),
            3: ("Eggs", 200),
            4: ("Chiken Lolipop", 450),
        }
        for key ,(name,price) in food_items.items():
            print(f"Press { key}  to order {name} - ₹{price}")
        print("Press 0 to exit ")
        while(True):
            choice = int(input("Enter the choice here : "))
            if choice == 0:
                break
            elif choice in food_items:
                name , price = food_items[choice]
                quantity = int(input("Enter the quantity here : "))
                self.__order[name] = self.__order.get(name,0) +(price*quantity)

            else:
                print("Enter the valid no.")
    def calculate_gst (self):
        __total = 0 
        for key in self.__order.values():
            __total +=key
        
        __gst = __total *(0.12)
        __final_bill = __total - __gst
        return __gst , __final_bill
    
    def __str__(self):
        gst ,final_bill = self.calculate_gst()
        return f"The gst amount is : {gst}\nFinal bill is: {final_bill}"



class Breverages(FoodItems):
    def __init__(self):
        self.__order = {}
        print("Food available : \n")
        food_items = {
            1: ("Cold Coffee", 180),
            2: ("Ice Tea", 340),
            3: ("KitKat shake", 200),
            4: ("Matcha", 450),

        }
        for key ,(name,price) in food_items.items():
            print(f"Press { key}  to order {name} - ₹{price}")
        print("Press 0 to exit ")
        while(True):
            choice = int(input("Enter the choice here : "))
            if choice == 0:
                break
            elif choice in food_items:
                name , price = food_items[choice]
                quantity = int(input("Enter the quantity here : "))
                self.__order[name] = self.__order.get(name,0) +(price*quantity)

            else:
                print("Enter the valid no.")
    def calculate_gst (self):
        __total = 0 
        for key in self.__order.values():
            __total +=key
        
        __gst = __total *(0.18)
        __final_bill = __total - __gst
        return __gst , __final_bill
    
    def __str__(self):
        gst ,final_bill = self.calculate_gst()
        return f"The gst amount is : {gst}\nFinal bill is: {final_bill}"
