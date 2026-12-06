# from Assignments.FunctionsAssigment.ResultManangement import calculate_total
from Registration import Validate
from storage import store_expense,fetch_expense,save_all_expense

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
        if self.__validate:
            while(True):
                print("Enter 1 to add Expense")
                print("Enter 2 if you added all your expenses")
                choice = int(input("Enter your choice here : "))

                if choice == 1:
                    expense = input("Enter your expense type here : ")
                    amount = float(input("Enter your expense amount here : "))
                    self.__obj = {"id": self.__id,expense : amount}
                    collection.append(self.__obj)
                elif choice == 2:
                    break
            for o in collection:
                store_expense(o)
        else:
            return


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
        pass

    
# e = Expenses(101)
# e.addExpense()
# e.deleteExpenses()
# e.updateExpenses()

# e.viewExpenses()