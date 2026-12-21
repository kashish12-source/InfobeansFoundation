import mysql.connector
con = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    passwd = 'Kashish@9009',
    database = 'infobeans'

)

if con.is_connected():
    print("Connection successful")
print(type(con))
