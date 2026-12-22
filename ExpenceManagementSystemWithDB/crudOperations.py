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
        if not self.__validate:
            print("User is not valid")
            return

        pool = get_pool()
        with pool.get_connection() as con:
            try:
                with con.cursor(dictionary=True) as cursor:
                    category = input("Enter the category you want to delete here : ")
                    sql = "delete from expenses where u_id = %s and e_name = %s"
                    cursor.execute(sql, (self.__id, category))
                    con.commit()
                    if cursor.rowcount > 0:
                        print("Item has been deleted successfully")
                    else:
                        print("No such expenses are available")
            except mysql.connector.Error as e:
                print(e)
                con.rollback()
                print("There is some problem in performing the operation ")             
            

    def updateExpenses(self):
        if not self.__validate:
            print("User is not valid ")
            return
        
        if self.__validate:
            pool = get_pool()
            try:
                with pool.get_connection() as con:
                    with con.cursor() as cursor:

                        category = input("Enter the category you want to update here : ")
                        amount = float(input("Enter the amount here : "))
                        sql = "update expenses set amount = %s where u_id = %s and e_name =%s"

                        cursor.execute(sql,(amount,self.__id,category))
                        
                        con.commit()
                        print("Amount has been updated successfully")
            except mysql.connector.Error as e:
                print(e)
                if con is not None:
                    con.rollback()
                    print("Ther is some problem in executing the operation ")


    def viewExpenses(self):
        if not self.__validate:
            print("User is not valid ")
            return
        
        if self.__validate:
            pool = get_pool()
            try : 
                with pool.get_connection() as con:
                    with con.cursor(dictionary = True) as cursor:
                        sql = "select * from expenses where u_id = %s"
                        cursor.execute(sql,(self.__id,))
                        user = cursor.fetchall()
                        
                        for item in user :
                            for key,val in item.items():

                                print(f"{str(key)} - {str(val)}" ,end="   ")
                            print()


                    
            except mysql.connector.Error as e :
                print(e)
                if con is not None:
                    print("There is some problem in executing the query")
                    con.rollback()


    
    def expenseAnalysis(self):
            if not self.__validate:
                print("User is not valid")
                return

            pool = get_pool()
            try:
                with pool.get_connection() as con:
                    with con.cursor(dictionary=True) as cursor:
                        # 1. Total expenses for this user
                        sql_total = "SELECT SUM(amount) AS total FROM expenses WHERE u_id = %s"
                        cursor.execute(sql_total, (self.__id,))
                        total_row = cursor.fetchone()
                        total = float(total_row["total"] or 0)

                        # 2. Category-wise totals (highest first)
                        sql_cat = """
                            SELECT e_name, SUM(amount) AS cat_total
                            FROM expenses
                            WHERE u_id = %s
                            GROUP BY e_name
                            ORDER BY cat_total DESC
                        """
                        cursor.execute(sql_cat, (self.__id,))
                        categories = cursor.fetchall()

                        salary = float(self.__user.get("salary") or 0)
                        print(f"Salary            : {salary:.2f}")
                        print(f"Total Expenses    : {total:.2f}")
                        print(f"Remaining Balance : {salary - total:.2f}")

                        if categories:
                            print("\nCategory Breakdown:")
                            for row in categories:
                                print(f"  {row['e_name']} : {float(row['cat_total']):.2f}")
                            top = categories[0]
                            print(f"\nHighest Spending Category: {top['e_name']} ({float(top['cat_total']):.2f})")
                        else:
                            print("No expenses recorded yet.")
            except mysql.connector.Error as e:
                print(e)