# 6. Exam Evaluation System
# Problem Statement

# Marks are evaluated differently.

# Create:

# abstract class Exam

# Child:

# MCQExam
# PracticalExam
# VivaExam

# Each calculates grades differently.



from abc import ABC ,abstractmethod

class Evaluated(ABC):
    @abstractmethod
    def calculate_grades(self):
        pass 


class MCQExam(Evaluated):
    def __init__(self):
        print("Enter the details of the MCQExam here ")
        self.__no_of_question = int(input("Enter the no. of question in the exam : "))
        self.__correct_question = int(input("Enter the no. of correct question : "))
    
    def calculate_grades(self):
        if self.__correct_question <= self.__no_of_question:
            total = self.__no_of_question *2
            marks = self.__correct_question *2
            percentage = (marks/total) *100

            if percentage >= 90:
                return "A"
            elif 90 > percentage >=80:
                return "B"
            elif 80 > percentage >=70:
                return "C"
            elif 70> percentage >=60:
                return "D"
            else :
                return "FAIL"
    def __str__(self):
        return f"The Grade of the student is : {self.calculate_grades()}\n"


class PracticalExam(Evaluated):
    def __init__(self):
        print("Enter the details of the practical exam here ")
        self.__no_of_question = int(input("Enter the no. of question in the exam : "))
        self.__correct_question = int(input("Enter the no. of correct question : "))
    
    def calculate_grades(self):
        if self.__correct_question <= self.__no_of_question:
            total = self.__no_of_question *5
            marks = self.__correct_question *5
            percentage = (marks/total) *100

            if percentage >= 90:
                return "A"
            elif 90 > percentage >=80:
                return "B"
            elif 80 > percentage >=70:
                return "C"
            elif 70> percentage >=60:
                return "D"
            else :
                return "FAIL"
    def __str__(self):
        return f"The Grade of the student is : {self.calculate_grades()}\n"


class VivaExam(Evaluated):
    def __init__(self):
        print("Enter the details of the viva exam here ")
        self.__no_of_question = int(input("Enter the no. of question in the exam : "))
        self.__correct_question = int(input("Enter the no. of correct question : "))
    
    def calculate_grades(self):
        if self.__correct_question <= self.__no_of_question:
            total = self.__no_of_question *10
            marks = self.__correct_question *10
            percentage = (marks/total) *100

            if percentage >= 90:
                return "A"
            elif 90 > percentage >=80:
                return "B"
            elif 80 > percentage >=70:
                return "C"
            elif 70> percentage >=60:
                return "D"
            else :
                return "FAIL"
    def __str__(self):
        return f"The Grade of the student is : {self.calculate_grades()}\n"

