# Q2. Thread using Thread class

# Create a class NumberThread by inheriting from Thread.
# - Override the run() method.
# - Print numbers from 1 to 20.
# - Create and start three objects of this class.

from threading import Thread, current_thread 
import time

class NumberThread(Thread):
    def print_number(self):
        for i in range(1,21):
            print(f"{i} , current_thread = {current_thread().name} \n")
    def run(self):
        self.print_number()

t1 = NumberThread()
t2 = NumberThread()
t3 = NumberThread()

t1.name="Thread T1"
t2.name="Thread T2"
t3.name="Thread T3"

t1.start()
t2.start()
t3.start()