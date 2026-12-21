from db_con_with_pool import get_pool
import mysql.connector

def insert_record():
    pool = get_pool()
    try:
        
        with pool.get_connection() as con:
            with con.cursor() as cursor:
                print(f"Type of con: {con}")
                sql  = "insert into curd_testing (name,salary) values (%s,%s)"
                name = input("Enter the name of the user here : ")
                salary = float(input('Enter the salary of the user here : '))
                cursor.execute(sql,(name,salary))
                con.commit()
                print("record has been inserted successfully")
    except mysql.connector.Error as e :
        if con is not None:
            con.rollback()
            print("There is some operational error")

def delete_recode():
    pool = get_pool()
    try:
        with pool.get_connection() as con:
            with con.cursor() as cursor:
                sql = "delete from curd_testing where id = %s"
                id = int(input("Enter the id here :"))
                cursor.execute(sql,(id,))
                con.commit()
                print("Record has been deleted successfully")
    except mysql.connector.Error as e : 
        print(e)
        if  con is not None:
            con.rollback()
    
def update_record():
    pool = get_pool()
    try:
        with pool.get_connection() as con:
            with con.cursor() as cursor:
                print(con.pool_name)
                sql = "update curd_testing set salary = %s where id = %s"
                id = int(input("Enter the id here : "))
                salary = float(input("Enter salary here : "))
                
                cursor.execute(sql,(salary,id))
                con.commit()
                print("Record has been updated successfully")
    except mysql.connector.Error as e:
        print(e)
        if con is not None:
            con.rollback()


    
# insert_record()
update_record()
# delete_recode()
