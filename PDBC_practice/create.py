import mysql.connector
con = None

try :
    con = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        passwd = 'Kashish@9009',
        database = 'infobeans'
    )
    if con.is_connected() :
        cursor = con.cursor()
        sql = "create table if not exists curd_testing(id int primary key auto_increment,name varchar(30),salary decimal(10,2))"
        cursor.execute(sql)
        con.commit()
        print('Table has been created successfully')
    

except mysql.connector.Error as e:
    print(e)

finally :
    if con.is_connected()  and con is not None:
        con.close()
        print("Database has been closed ")

