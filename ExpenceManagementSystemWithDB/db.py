from configparser import Error
from mysql.connector import pooling 

def get_pool():
    pool = None
    try:
        pool = pooling.MySQLConnectionPool(
            host = 'localhost',user = 'root',passwd = 'Kashish@9009',database = 'expense_management',pool_size = 5
        )
    except Error as e:
        print(e)
    return pool



