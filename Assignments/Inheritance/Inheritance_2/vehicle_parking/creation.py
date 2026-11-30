from vehicle import Bus,Bike,Car
from storage import store_data ,fetch_data

bi = Bike()
bu = Bus()
ca =Car()
open("parking.txt",'wb').close()

store_data(bi)
store_data(bu)
store_data(ca)
fetch_data()
