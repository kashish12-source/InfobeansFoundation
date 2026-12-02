# 15. Payment Processing System
# Problem Statement

# Payment methods process payments differently.

# Create:

# abstract class Payment

# Child:

# CreditCard
# DebitCard
# UPI
collection = {
    101:{
        "name":'kashish',
        "pin":123,
        "account_no" :7489,
        "bank":"SBI"
    },
    102:{
        "name":"piyush",
        "pin":345,
        "account_no":2354,
        "bank":"HDFC"
    }
}

from abc import ABC, abstractmethod
class Payment(ABC):

    @abstractmethod
    def pay_with_validation(self):
        pass 

class CreditCard(Payment):
    def __init__(self, id,account_no, pin):
        self.__id = id 
        self.__account_no=account_no
        self.__pin = pin 

    def pay_with_validation(self):
        if self.__id in collection:
            if collection[self.__id]["account_no"] ==  self.__account_no:
                if collection[self.__id]["pin"] == self.__pin:
                    print("Payment with Credit Card is successfully")
                    print("Congrats Your credit card score is increased by 1")

                    return True
                else:
                    print("You have entered wrong pin")
                    return False
            else:
                print("You have entered invalid account_no")
                return False
        else:
            print("Id not found")
            return False 


class UPI(Payment):
    def __init__(self, id,account_no, pin,r_id,r_account_no):
        self.__id = id 
        self.__account_no=account_no
        self.__pin = pin 
        self.__r_account_no = r_account_no
        self.__r_id = r_id 
        self.__valid_r = False
        self.__valid_s= False

    def pay_with_validation(self):
        if self.__id in collection:
            if collection[self.__id]["account_no"] ==  self.__account_no:
                if collection[self.__id]["pin"] == self.__pin:
                    self.__valid_s = True
                    
                else:
                    print("You have entered wrong pin")
                    
            else:
                print("You have entered invalid account_no")
                
        else:
            print("Id not found")
            return False 
        if self.__id in collection:
            if collection[self.__r_id]["account_no"] ==  self.__account_no:
                    self.__valid_r = True
                    
            else:
                    print("You have entered wrong recievers account_no")
                    
         
        if self.__valid_r and self.__valid_s:
            print("Payment is successful")
        else:
            print("Payement is not possible ")


class DebitCard(Payment):
    def __init__(self, id,account_no, pin):
        self.__id = id 
        self.__account_no=account_no
        self.__pin = pin 

    def pay_with_validation(self):
        if self.__id in collection:
            if collection[self.__id]["account_no"] ==  self.__account_no:
                if collection[self.__id]["pin"] == self.__pin:
                    print("Payment with Debit Card is successfully")
                    # print("Congrats Your credit card score is increased by 1")

                    return True
                else:
                    print("You have entered wrong pin")
                    return False
            else:
                print("You have entered invalid account_no")
                return False
        else:
            print("Id not found")
            return False 


print("===================Credit Card===================")
c = CreditCard(101,7489,123)
c.pay_with_validation ()
print("===================Debit Card====================")
d = DebitCard(102,2354,345)
d.pay_with_validation()
print("===================UPI Payment===================")
d =UPI(102,2354,345,101,7489)
d.pay_with_validation()



    