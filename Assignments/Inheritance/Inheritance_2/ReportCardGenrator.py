# 18. Report Card Generator
# Problem Statement

# Different grading systems exist.

# Create:

# abstract class Student

# Child:

# SchoolStudent
# CollegeStudent

# Each generates grades differently.
from abc import ABC , abstractmethod
class Student(ABC):
    @abstractmethod
    def generate_report(self):
        pass 

class SchoolStudent(Student):
    def __init__(self,name,age,parent,stuendt_of, type_of_exam,marks_objtained,total_marks):
        self.__name =name
        self.__age = age 
        self.__parent = parent
        self.__student_of = stuendt_of
        self.__type_of_exam = type_of_exam
        self.__marks_obtained = marks_objtained
        self.__total_marks = total_marks
    
    def generate_report(self):
        print("\t\tReport Card")
        print(f"Namme : {self.__name}")
        print(f"Parent : {self.__parent}")
        print(f"Class : {self.__student_of}")
        print()
