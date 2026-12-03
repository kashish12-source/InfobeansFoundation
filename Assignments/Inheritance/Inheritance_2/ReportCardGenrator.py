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
    def __init__(self,name,age,parent,stuendt_of, type_of_exam,e_marks,h_marks,so_marks,s_marks,m_marks,total_marks):
        self.__name =name
        self.__age = age 
        self.__parent = parent
        self.__student_of = stuendt_of
        self.__type_of_exam = type_of_exam
        self.__e_marks= e_marks
        self.__h_marks=h_marks
        self.__so_marks = so_marks
        self.__s_marks = s_marks 
        self.__m_marks = m_marks 
        self.__total_marks = total_marks
        self.__marks_obtained = self.__e_marks+self.__h_marks+self.__so_marks+self.__m_marks+self.__s_marks

    def generate_report(self):
        print(f"\t  {self.__type_of_exam} Exam")
        print(f"  Namme : {self.__name}")
        print(f"  Parent : {self.__parent}")
        print(f"  Class : {self.__student_of}")
        print(f"\tMarks Obtained in Every Subject is ")
        print(f"\t\tSubject\t\tMarks")
        print(f"\t\tHindi\t\t{self.__h_marks}")
        print(f"\t\tEnglish\t\t{self.__e_marks}")
        print(f"\t\tMaths\t\t{self.__m_marks}")
        print(f"\t\tSo.Science\t{self.__so_marks}")
        print(f"\t\tScience\t\t{self.__s_marks}")
        print("------------------------------------------------------")
        print(f"\tTotal marks : {self.__total_marks}")
        print(f"\tMarks Obtained : {self.__marks_obtained}")
        percentage = (self.__marks_obtained/self.__total_marks)*100
        print(f"\tPercentage is : {percentage}")

        print("======================================================")


class CollegeStudent(Student):
    def __init__(self,name,age,parent,student_of, sem_name,branch_name,e_marks,h_marks,so_marks,s_marks,m_marks,total_marks):
        self.__name =name
        self.__age = age 
        self.__parent = parent
        self.__student_of = student_of
        self.__branch_name = branch_name
        self.__sem_name = sem_name
        self.__e_marks= e_marks
        self.__h_marks=h_marks
        self.__so_marks = so_marks
        self.__s_marks = s_marks 
        self.__m_marks = m_marks 
        self.__total_marks = total_marks
        self.__marks_obtained = self.__e_marks+self.__h_marks+self.__so_marks+self.__m_marks+self.__s_marks

    def generate_report(self):
        print(f"\t  {self.__sem_name} Exam")
        print(f"  Namme : {self.__name}")
        print(f"  Parent : {self.__parent}")
        print(f"  Class : {self.__student_of}")
        print(f"  Branch : {self.__branch_name}")
        print(f"  Semester : {self.__sem_name}")

        print(f"\tMarks Obtained in Every Subject is ")
        print(f"\t\tSubject\t\tMarks")
        print(f"\t\tC 101\t\t{self.__h_marks}")
        print(f"\t\tC 102\t\t{self.__e_marks}")
        print(f"\t\tC 103\t\t{self.__m_marks}")
        print(f"\t\tC 104\t{self.__so_marks}")
        print(f"\t\tC 105\t\t{self.__s_marks}")
        print("------------------------------------------------------")
        print(f"\tTotal marks : {self.__total_marks}")
        print(f"\tMarks Obtained : {self.__marks_obtained}")
        percentage = (self.__marks_obtained/self.__total_marks)*100
        print(f"\tPercentage is : {percentage}")

        print("======================================================")
s1 = CollegeStudent("kashish",20,"Dharmendra","IIST","7th SEM","CSE",78,89,90,96,93,500)
s1.generate_report()
print("\n\n")
c1 = SchoolStudent("kashish",20,"Dharmendra","Class 12","Half yearly",78,89,90,96,93,500)
c1.generate_report()
