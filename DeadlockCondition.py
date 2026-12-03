from threading import Thread,Lock,current_thread
import time 

class A :
    def __init__(self):
        self.lock = Lock()
    def m1(self,b_obj):
        self.lock.acquire()
        for i in range(5):
            print(f"{current_thread().name}")

            print(i*10)
            b_obj.p2()

            time.sleep(1)
        self.lock.release()
    
    def m2(self):
        self.lock.acquire()
        for i in range(5):
            print(i*10)
            time.sleep()
        self.lock.release()

class B :
    def __init__(self):
        self.lock = Lock()
    def p1(self,a_obj):
        self.lock.acquire()
        for i in range(5):
            print(f"{current_thread().name}")

            print(i*10)
            a_obj.m2()


            time.sleep(1)
        self.lock.release()
    
    def p2(self):
        self.lock.acquire()
        for i in range(5):
            print(i*10)
            time.sleep(1)
        self.lock.release()
        
a = A()
b = B()


t1 = Thread(target =a.m1,args=[b] )
t2 =Thread(target=b.p1,args=[a])

t1.name = "Thread T1"
t2.name = "Thread T2"

t1.start()
t2.start()


