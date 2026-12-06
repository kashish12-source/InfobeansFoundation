from Registration import Validate
from storage import store_expense

class Expenses:
    def __init__(self,id ):
        self.__id = id
        self.__validate = False
        v= Validate(self.__id)
        if v.validate_user():
            self.__validate = True
            print("User is validate successfully")
        else:
            print("User is not valid ")
           
    def display_category(self):
        print("1.Food\n2.Travel\n3.Shopping\n4.Rent")
        
    def addExpense(self):
        collection = []
        self.display_category()
        while(True):
            print("Enter 1 to add Expense")
            print("Enter 2 if you added all your expenses")
            choice = int(input("Enter your choice here : "))

            if choice == 1:
                expense = input("Enter your expense type here : ")
                amount = float(input("Enter your expense amount here : "))
                self.__obj = {expense : amount}
                collection.append(self.__obj)
            elif choice == 2:
                break
        for o in collection:
            store_expense(o)

    def deleteExpenses(self):
        pass

    
    def updateExpenses(self):
        pass

    
    def viewExpenses(self):
        pass

    
    def expenseAnalysis(self):
        pass

    
e = Expenses(101)
