# Q5. Use join()

# Create two threads:
# - First thread prints numbers 1–10.
# - Second thread prints numbers 11–20.
# Ensure the main thread waits until both threads finish before printing Main thread completed.


from threading import Thread, current_thread
class Upto10(Thread):
    def printing(self):
        for i in range(1,11):
            print(f"{i} current thread is : {current_thread().name}\n")
    
    def run(self):
        self.printing()

class Upto20(Thread):
    def printing(self):
        for i in range(11,21):
            print(f"{i} The current thread is : {current_thread().name}\n")

    def run(self):
        self.printing()



t1 = Upto20()
t2 = Upto10()

t2.name = "t2"
t1.name = "t1"

t1.start()
t2.start()

t1.join()
t2.join()
print("Main thread completed ")


    