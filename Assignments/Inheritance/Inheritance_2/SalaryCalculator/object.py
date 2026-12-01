from storage import store_data,fetch_data
from salary import FreeLancer,PrivateEmployee,GovernmentEmployee

e1 = FreeLancer()
e2 =PrivateEmployee()
e3 = GovernmentEmployee()

store_data(e1)
store_data(e2)
store_data(e3)

data = fetch_data()
for i in data:
    print(i)
