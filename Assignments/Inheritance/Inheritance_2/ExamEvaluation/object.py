from ExamEvaluation  import VivaExam ,MCQExam,PracticalExam
from storage import store_data , fetch_data

v1 = VivaExam()
m1 = MCQExam()
p1 = PracticalExam()
open("Examstorage.txt",'wb').close()
store_data(v1)
store_data(m1)
store_data(p1)

fetch_data()

