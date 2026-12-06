from storage import fetch_data
class Register:
   
    def __init__(self):
        self.__name = input("Enter the name of the user here :")
        self.__id = int(input("Enter the id here : "))
        self.__contact = input("Enter your contact no. here : ")
        self.__salary = float(input("Enter the salary here : "))

    def to_dict(self):
        return {
            "name" : self.__name,
            "contact" : self.__contact,
            "id": self.__id ,
            "salary":self.__salary

        }
    def __str__(self):
        return f"Name : {self.__name}\nID : {self.__id}\nContact : {self.__contact}\nSalary : {self.__salary}"

    def ger_sala(self):
        return self.__salary
        

class Validate:
    def __init__(self,id):
        self.__id = id
    
    def validate_user(self):
        users = fetch_data()
        for user in users:
            if user["id"] == self.__id :
                print(f"The user is valid with name : {user["name"]}")
                return user
        print("Invalid ID")
        return None


