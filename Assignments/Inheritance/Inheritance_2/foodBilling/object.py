
from storage import store_data,fetch_data
from foodbill import VegFood,NonVeg,Breverages

v = VegFood()

n = NonVeg()

b = Breverages()

open ("food.pkl",'wb').close()
store_data(v)
store_data(b)
store_data(n)
fetch_data()
