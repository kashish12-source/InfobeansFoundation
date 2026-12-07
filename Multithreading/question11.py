# Q11. Multiple threads with one Lock

# Create four threads that access a shared list.

# Each thread should:
# - Acquire a lock.
# - Append 5 elements to the list.
# - Release the lock.
# Verify the final list length.

from threading import Lock, Thread
l = []
class Check:
    def __init__(self):
        self.lock = Lock()

    def increment(self):
        self.lock.acquire()

        global l
        for _ in range(5):
            val = input("Enter the name of the element here : ")
            l.append(val)
        print("-"*130)

        self.lock.release()
    
c = Check()
for i in range(5):
    t = Thread(target= c.increment)
    t.start()
    t.join()

print(len(l))
for i in l: 
    print(i)
    
    