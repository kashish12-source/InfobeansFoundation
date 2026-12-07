# ate Deadlock

# Create two locks:
# lock1 = Lock()lock2 = Lock()



# Create two threads:
# - Thread 1 acquires lock1 and then tries to acquire lock2.
# - Thread 2 acquires lock2 and then tries to acquire lock1.
# # Observe the deadlock. Then fix it by acquiring locks in a consistent order.

from threading import Lock,Thread
class Deadlock:
    def __init__(self):
        self.__lock = Lock()
        self.__lock1= Lock()

    def task1(self):
        self.__lock.acquire()
        print("Lock 1 is acquired")
        self.__lock.release()
        self.__lock1.acquire()
        print("Lock 2 is acquired")
        self.__lock1.release()

    
    def task2(self):
        self.__lock.acquire()
        print("Lock 1 is acquired by task2")
        self.__lock.release()

        self.__lock1.acquire()
        print("Lock 2 is acquired by task2")
        self.__lock1.release()
        
    
d = Deadlock()
t1 = Thread(target=d.task1)
t2 = Thread(target=d.task2)

t1.start()
t2.start()

t1.join()
t2.join()