from InterestCalculator import HomeLoan,EducationLoan,CarLoan
from storage import store_data,fetch_data

c1 = CarLoan()
store_data(c1)
fetch_data()

print("\n\n")
h1 = HomeLoan()
store_data(h1)
fetch_data()
print("\n\n")
e1 = EducationLoan()
store_data(e1)
fetch_data()
