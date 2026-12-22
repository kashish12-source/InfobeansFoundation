# from Assignments.FunctionsAssigment.ResultManangement import calculate_total
from Registration import Validate,Register
from db import get_pool
import mysql.connector
from storage import store_expense,fetch_expense,save_all_expense

class Expenses:
    def __init__(self,id ):
        self.__id = id
        self.__validate = False
        self.__user = None
        v= Validate(self.__id)
        user = v.validate_user()
        if user :
            self.__validate = True
            self.__user = user
            print("User is validate successfully")
        else:
            print("User is not valid ")
  
    def display_category(self):
        print("1.Food\n2.Travel\n3.Shopping\n4.Rent")
        
    def addExpense(self):
        pool = get_pool()
        try:
                
            if self.__validate:
                while(True):
                    with pool.get_connection() as con:
                        with con.cursor(dictionary = True) as cursor:
                            sql = "insert into expenses (u_id,e_name ,amount) values(%s,%s,%s)"

                            print("Enter 1 to add Expense")
                            print("Enter 2 if you added all your expenses")
                            choice = int(input("Enter your choice here : "))

                            if choice == 1:
                                expense = input("Enter your expense type here : ")
                                amount = float(input("Enter your expense amount here : ")) 
                                cursor.execute(sql,(self.__id,expense,amount))
                                con.commit()
                                print("Expense has been added successfully")
                            else:
                                break
        except mysql.connector.Error as e :
            print(e)
            if con is not None:
                con.rollback()
                print("There is problem in solving an operation ")



    def deleteExpenses(self):
        if self.__validate:
            category = input("Enter the category you want to delete here : ")
            data = fetch_expense() or []
            found = False
            for item in data[:]:
                if item.get("id") == self.__id and category in item:
                    del item[category]
                    found = True
                    if len(item ) == 1:
                        data.remove(item)
            if found :
                save_all_expense(data)
                print("category removed successfully")
            else:
                print("category not found ")
        else:
            print("User is not valid")

    def updateExpenses(self):
        if self.__validate:
            category = input("Enter the category you want to update here : ")
            amount = float(input("Enter the amount here : "))
            data = fetch_expense()or []
            found = False
            for item in data:
                if  item.get("id") == self.__id and category in item:
                    item[category] = amount
                    found = True
            if found :
                save_all_expense(data)
                print("amount updated successfully")
            else:
                print("category not found")
        else:
            print("User is not valid")

    def viewExpenses(self):
        if self.__validate:
            data = fetch_expense()
            for items in data:
                print(items)


    
    def expenseAnalysis(self):
        if not self.__validate:
            print("User is not valid")
            return

        salary = self.__user.get("salary", 0)
        total = 0
        data = fetch_expense() or []

        for item in data:
            if item.get("id") == self.__id:
                for key, val in item.items():
                    if key != "id":
                        total += val

        print(f"Total Expenses: {total}")
        print(f"Salary: {salary}")
        print(f"Remaining Balance: {salary - total}")
        return total
            

    


