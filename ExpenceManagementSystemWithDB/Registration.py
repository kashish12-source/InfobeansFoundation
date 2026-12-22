from storage import fetch_data
from db import get_pool
import mysql.connector
class Register:
    
            
    def __init__(self):
        self.__name = input("Enter the name of the user here :")
        
        self.__contact = input("Enter your contact no. here : ")
        self.__salary = float(input("Enter the salary here : "))

    
        pool = get_pool()
        try:
            with pool.get_connection() as con:
                with con.cursor() as cursor:
                    sql = "insert into register_user (name ,contact,salary) values(%s,%s,%s)"
                    cursor.execute(sql,(self.__name,self.__contact,self.__salary))
                    con.commit()
                    print("User registered successfully")
        except mysql.connector.Error as e :
            print(e)
            if con is not None:
                con.rollback()
                print("There is bug in executing the query ")


class Validate:
    def __init__(self,id):
        self.__id = id
    

    
    def validate_user(self):
        pool = get_pool()
        try:
            with pool.get_connection() as con :
                with con.cursor(dictionary = True) as cursor:
                    sql = "select * from register_user where id =%s "
                    cursor.execute(sql,(self.__id,))
                    user = cursor.fetchone()
                    if user:
                        print("User is valid")
                    else:
                        print("User is not valid ")

            return user 
        except mysql.connector.Error as e:
            print(e)
            if con is not None:
                con.rollback()
                print("There is some problem in executing the operation ")
        
                



