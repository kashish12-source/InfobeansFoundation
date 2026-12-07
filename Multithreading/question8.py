# Q8. Sleep and execution

# Create three threads that print their names five times.

# Use time.sleep() with different delays and observe the execution order.

from threading import current_thread,Thread
import time
class Threading:
    def Thread_1(self,n):
        for i in range(5):
            print(f"{current_thread().name}")
            time.sleep(n)
    
th = Threading()
t1 = Thread(target=th.Thread_1,args= [1])
t2 = Thread(target=th.Thread_1,args=[2])
t3 = Thread(target= th.Thread_1,args=[3])
t1.name = "T1"
t2.name = "T2"
t3.name = "T3"

t1.start()
t2.start()
t3.start()


        

