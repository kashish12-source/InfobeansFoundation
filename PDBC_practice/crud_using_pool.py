from db_con_with_pool import get_pool
import mysql.connector

def insert_record():
    con = None
    cursor= None
    try:
        pool = get_pool()
        con = pool.get_connection()
        if con is not None:
            cursor = con.cursor()
            name = input("Enter the name of the user here : ")
            salary = float(input("Enter the salary of the user here : "))

            sql = "insert into curd_testing (name,salary) values(%s,%s)"
            cursor.execute(sql,(name,salary))
            con.commit()
            print("Record has been inserted successfully")
    except mysql.connector.Error as e:
        if con is not None:
            con.rollback()
    finally:
        if cursor is not None:
            cursor.close()
            print("Cursor has been closed")
        if con is not None:

            con.close()
            print('Connection is closed')

def delete_recode():
    con = None
    cursor = None
    try:
        pool = get_pool()
        con = pool.get_connection()
        if con is not None:
            cursor = con.cursor()
            id = int(input("Enter the id you want to delete here : "))
            sql = "delete from curd_testing where id = %s"
            cursor.execute(sql,(id,))
            con.commit()
            print("The record has been deleted successfully")

    except mysql.connector.Error as e :
        if con is not None:
            con.rollback()
            print("Their is some problem in the operation execution ")
    finally:
        if cursor is not None:
            cursor.close()
            print("Cursor has been closed")
        if con is not None:
            con.close()
            print("Connection has been closed ")
    

def update_record():
    con = None
    cursor = None
    try:
        pool = get_pool()
        con = pool.get_connection()
        if con is not None:
            cursor = con.cursor()
            id = int(input("Enter the id here : "))
            name = input("Enter the new name here : ")
            sql = "update curd_testing set name = %s where id =%s"
            cursor.execute(sql,(name,id))
            con.commit()
            print("Operation successful")


    except mysql.connector.Error as e:
        if con is not None:
            con.rollback()
            print("Operation has not been executed completely ")
    finally :
        if cursor is not None:
            cursor.close()
            print("Cursor has been closed ")

        if con is not None:
            con.close()
            print("Connection has been closed")
insert_record()
# update_record()
# delete_recode()





