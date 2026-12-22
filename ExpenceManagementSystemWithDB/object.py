from Registration import Register,Validate
from storage import store_data,fetch_data,fetch_expense,store_expense
from crudOperations import Expenses

u1 = Register()
store_data(u1)
fetch_data()
u2= Register()
store_data(u2)
fetch_data
v = Validate(102)
v.validate_user()

e = Expenses(101)
e.addExpense()
e.deleteExpenses()
e.updateExpenses()
e.expenseAnalysis()
e.viewExpenses()
