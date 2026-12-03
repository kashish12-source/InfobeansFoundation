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

    @abstractmethod
    def taking_marks(self):
        pass 

class SchoolStudent(Student):
    def __init__(self,name,age,parent,stuendt_of, type_of_exam):
        self.__name =name
        self.__age = age 
        self.__parent = parent
        self.__student_of = stuendt_of
        self.__type_of_exam = type_of_exam
        
    def get_marks(self,e_marks,h_marks,so_marks,s_marks,m_marks,total_marks):
        self.__e_marks= e_marks
        self.__h_marks=h_marks
        self.__so_marks = so_marks
        self.__s_marks = s_marks 
        self.__m_marks = m_marks 
        self.__total_marks = total_marks

        self.__marks_obtained = self.__e_marks+self.__h_marks+self.__so_marks+self.__m_marks+self.__s_marks

    def generate_report(self):
        print("\t\tReport Card")
        print(f"Namme : {self.__name}")
        print(f"Parent : {self.__parent}")
        print(f"Class : {self.__student_of}")
        print()
