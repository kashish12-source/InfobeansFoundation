# Q7. Thread using target and class

# Implement the same task using two approaches:
# 1. Thread(target=function)
# 2. Inheriting from Thread class.

from threading import Thread
class Students(Thread):
    def display(self):
        print("Displaying is executing ")
    def run(self):
        self.display()

def outer():
    print()
    
    print("Calling the outer function ")

s = Students()

s.start()

t = Thread(target=outer())
