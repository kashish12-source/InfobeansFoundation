# 20. Ticket Booking System
# Problem Statement

# Ticket prices differ by seat category.

# Create:

# abstract class Ticket

# Child:

# SilverTicket
# GoldTicket
# PlatinumTicket
# from Assignments.Inheritance.Inheritance_2.CourierManagement import available_places
avail_movies = {
    "Dhurandar":{"price": 230,"avail_tickets":254},
    "Badshah":{"price": 340,"avail_tickets":24},
    "LailaMajnu":{"price": 220,"avail_tickets":94},
    "HanumanAnsh":{"price": 630,"avail_tickets":354}
}


from abc import ABC, abstractmethod
class Ticket(ABC):
    @abstractmethod
    def booking(self):
        pass 

class SilverTicket(Ticket):
    def __init__(self):
        for key ,val in avail_movies.items():
            
            print(f"{key} : price : {val["price"]}, avail_ticket : {val["avail_tickets"]}")
        self.__movie = input("Enter the name of the movie here : ")
        
    
    def booking(self):
        if self.__movie in avail_movies:
            tickets = int(input("Enter the no. of tickets you want : "))
            if tickets <=avail_movies[self.__movie]["avail_tickets"]:
                print("Tickets are booked ")
                amount = avail_movies[self.__movie]["price" ]*tickets+500
                print(f"Your amount is : {amount}")

                avail_movies[self.__movie]["avail_tickets"] -= tickets
            else:
                print("Tickets not available")
        else:
            print("Movie not available ")
    


class GoodTicket(Ticket):
    def __init__(self):
        for key , (price,avail_tickets) in avail_movies.items():
            
            print(f"{key} : price : { price}, avail_ticket : {avail_tickets}")
        self.__movie = input("Enter the name of the movie here : ")
        
    
    def booking(self):
        if self.__movie in avail_movies:
            tickets = int(input("Enter the no. of tickets you want : "))
            if tickets <=avail_movies[self.__movie]["avail_tickets"]:
                print("Tickets are booked ")
                amount = avail_movies[self.__movie]["price" ]*tickets+1000
                print(f"Your amount is : {amount}")
                
                avail_movies[self.__movie]["avail_tickets"] -= tickets
            else:
                print("Tickets not available")
        else:
            print("Movie not available ")
    


class PlatinumTicket(Ticket):
    def __init__(self):
        for key , (price,avail_tickets) in avail_movies.items():
            
            print(f"{key} : price : { price}, avail_ticket : {avail_tickets}")
        self.__movie = input("Enter the name of the movie here : ")
        
    
    def booking(self):
        if self.__movie in avail_movies:
            tickets = int(input("Enter the no. of tickets you want : "))
            if tickets <=avail_movies[self.__movie]["avail_tickets"]:
                print("Tickets are booked ")
                amount = (avail_movies[self.__movie]["price" ]*tickets )
                print(f"Your amount is : {amount}")
                
                avail_movies[self.__movie]["avail_tickets"] -= tickets
            else:
                print("Tickets not available")
        else:
            print("Movie not available ")
    

print("1. Silver Ticket")
print("2. Gold Ticket")
print("3. Platinum Ticket")

choice = int(input("Enter your choice: "))

if choice == 1:
    obj = SilverTicket()
    obj.booking()

elif choice == 2:
    obj = GoodTicket()
    obj.booking()

elif choice == 3:
    obj = PlatinumTicket()
    obj.booking()

else:
    print("Invalid choice")