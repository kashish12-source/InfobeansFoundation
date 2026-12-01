from carFare import SedanRide,SUVRide,MiniRide
from storage import store_data , fetch_data

c1 = SedanRide()
c2 = SUVRide()
c3 = MiniRide()

open("car.txt" ,"w").close()

store_data(c1)
store_data(c2)
store_data(c3)

fetch_data()
