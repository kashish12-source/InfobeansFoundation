from configparser import Error
from mysql.connector import pooling
print(pooling)
def get_pool():
    pool =None
    try:
        pool = pooling.MySQLConnectionPool(
            host = "localhost",user = "root", passwd = "Kashish@9009", database = "infobeans",pool_size=5
        )
    except Error as e:
        print(e)
    return pool
