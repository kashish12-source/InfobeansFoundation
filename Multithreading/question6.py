# Q6. Thread with arguments

# Create a function that accepts:
# - Student name.
# - Roll number.
# - Marks.

from threading import Thread,current_thread

class Student:

    def display(self,name,roll_number,marks):
        print(f"Name of the student is : {name }")
        print(f"Roll Number of the student is : {roll_number }")
        print(f"Marks of the student is : {marks }")
   
s = Student()
t = Thread(target= s.display,args=["kashish","1099",98])
t.start()

