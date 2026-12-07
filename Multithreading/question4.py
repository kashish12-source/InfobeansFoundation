# Q4. Identify the current thread

# Create five threads and print:
# - Thread name.
# - Thread ID.
# - Whether the thread is alive.
# - Main thread name.
# Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().
# from Assignments.StringFunctionAssignment.question11 import tar
from threading import Thread , current_thread, main_thread
class Checking:
    def t1(self):
        print(f"current thread is : {current_thread().name}")
        print(f"Thread Id is : {current_thread().ident}")
        print(f"check Is alive : {current_thread().is_alive}")
        print(f"check Main thread : {main_thread().name}")
        print("-" * 35)

c = Checking()
for i in range(5):
    t = Thread(target= c.t1)
    t.start()
    
