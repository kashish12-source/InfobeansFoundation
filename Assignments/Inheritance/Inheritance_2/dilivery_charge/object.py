from dilivery import BikeDelivery,TruckDelivery,DroneDelivery

from storage import store_data,fetch_data

b1 = BikeDelivery()
t1 = TruckDelivery()
d1 = DroneDelivery()
open("deliveryData.pkl", "wb").close()  # clears old records before appending
store_data(b1)
store_data(t1)
store_data(d1)


fetch_data()