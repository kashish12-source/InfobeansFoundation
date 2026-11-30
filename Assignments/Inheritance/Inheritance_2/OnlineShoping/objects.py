from storage import store_data,fetch_data
from customer import PremiumCustomer,VipCustomer,RegularCustomer

p1 = PremiumCustomer()
v1 = VipCustomer()
r1 = RegularCustomer()

open("onlineshoping.pkl", 'wb').close()


store_data(p1)
store_data(v1)
store_data(r1)

fetch_data()
