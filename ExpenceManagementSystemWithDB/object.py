from Registration import Register,Validate
from storage import store_data,fetch_data,fetch_expense,store_expense
from crudOperations import Expenses
# u1 = Register()
# u1.insert_user()
# v = Validate(1)
# v.validate_user()

e = Expenses(1)
# e.display_category()

# e.addExpense()
# e.deleteExpenses()
e.viewExpenses()

e.expenseAnalysis()
