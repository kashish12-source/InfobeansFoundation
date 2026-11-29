from electricity import Residential,Commercial,Industrial
from storage import store_data,fetch_data

r1 = Residential()
c = Commercial()
i = Industrial()
open("bill.pkl","wb").close()
store_data(c)
store_data(i)

store_data(r1)
fetch_data()
