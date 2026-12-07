# Q9. Demonstrate race condition

# Create a global variable:
# counter = 0
# Create two threads that increment the counter 1,000,000 times each.
# - Execute without a lock.
# - Execute with a lock.
# - Compare the results.

from threading import current_thread, Thread,Lock
counter = 0
class Counting:
    def __init__(self):
        self.lock = Lock()

    def increment(self):
        global counter
        while(counter<=1000000):
            counter+=1
            print(f"The value of counter is : {counter }  and thread name is : {current_thread().name }\n")

    def increment_with_lock(self):
        self.lock.acquire()
        global counter
        while(counter<=100):
            counter+=1
            print(f"The value of counter is : {counter }  and thread name is : {current_thread().name }\n")

        self.lock.release()

        
        

    
c = Counting()
t1 = Thread(target= c.increment_with_lock)

t2 = Thread(target= c.increment_with_lock)

t1.name = "T1 is running"
t2.name = "T2 is running"

t1.start()
t2.start()
