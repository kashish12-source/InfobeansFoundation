# 12. Authentication System
# Problem Statement

# Users can login using multiple methods.

# Create:

# abstract class Authentication

# Child:

# OTPAuth
# GoogleAuth
# FingerprintAuth

collection = []
def add_to_collection (obj):
    collection.append(obj)

from abc import ABC, abstractmethod
class Authentication (ABC):
    @abstractmethod
    def authenticate_credentials(self):
        pass 

class User:
    def __init__(self, name ,password ,id,contact,email):
        self.__name = name 
        self.__contact = contact 
        self.__id =id 
        self.__email = email 
        self.__password = password
    def get_password (self):
        return self.__password
    def get_id (self):
        return self.__id 
    def get_details (self):
        return self.__contact,self.__name ,self.__email

class OTPAuth(Authentication):
    def __init__(self,id ,contact):
        
        self.__contact = contact
        self.__id = id 
    def authenticate_credentials(self):
        for obj in collection :
            if obj.get_id() == self.__id:
                self.__obj = obj
                contact,name ,email = self.__obj.get_details()

                print(f"Otp has been sent on you contact no. {contact}")
                print("Verification successful")
                return True

        print("id not find ")

class GoogleAuth(Authentication):
    def __init__(self,id ,email):
        self.__email = email
        self.__id = id 
    def authenticate_credentials(self):
        for obj in collection :
            if obj.get_id() == self.__id:
                self.__obj = obj
                contact,name ,email = self.__obj.get_details()

                print(f"Otp has been sent on you email id {email}")
                print("Verification successful")
                return True

        print("id not find ")

class FingerprintAuth(Authentication):
    def __init__(self,id ,contact):
        
        self.__contact = contact
        self.__id = id 
    def authenticate_credentials(self):
        for obj in collection :
            if obj.get_id() == self.__id:
                self.__obj = obj
                contact,name ,email = self.__obj.get_details()

                print(f"Your fingers has been verified")
                print("Verification successful")
                return True

        print("id not find ")
        return False

# Creating User Objects
u1 = User("Kashish", "kashish123", 101, "9876543210", "kashish@gmail.com")
u2 = User("Rahul", "rahul123", 102, "8765432109", "rahul@gmail.com")
u3 = User("Priya", "priya123", 103, "7654321098", "priya@gmail.com")

# Adding users to collection
add_to_collection(u1)
add_to_collection(u2)
add_to_collection(u3)


# Testing OTP Authentication
print("\n----- OTP Authentication -----")
otp = OTPAuth(101, "9876543210")
otp.authenticate_credentials()


# Testing Google Authentication
print("\n----- Google Authentication -----")
google = GoogleAuth(102, "rahul@gmail.com")
google.authenticate_credentials()


# Testing Fingerprint Authentication
print("\n----- Fingerprint Authentication -----")
fingerprint = FingerprintAuth(103, "7654321098")
fingerprint.authenticate_credentials()