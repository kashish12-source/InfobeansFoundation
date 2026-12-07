# Q1. Create your first thread

# Create a program that:
# - Creates two threads.
# - Thread 1 prints numbers from 1 to 10.
# - Thread 2 prints alphabets from A to J.
# - Both threads should execute concurrently.

from threading import Thread, current_thread
import time 

class Printing:
    def numbers(self):
        for i in range(1,11):
            print(f"{i} current thread is :{current_thread().name}")

            time.sleep(1)

    def alphabets(self):
        for i in range(ord('A'),ord('J')+1):

            print(f"{chr(i)} current thread is :{current_thread().name}")
            time.sleep(1)

p = Printing()

t1 = Thread(target = p.numbers)
t2 = Thread(target= p.alphabets)

t1.name = "numbers t1"
t2.name = "alphabets.t2"

t1.start()
t2.start()

