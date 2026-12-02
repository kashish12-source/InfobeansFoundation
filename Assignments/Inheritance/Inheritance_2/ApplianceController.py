# 17. Smart Appliance Controller
# Problem Statement

# Different appliances behave differently.

# Create:

# abstract class Appliance

# Child:

# Fan
# AC
# WashingMachine
import time
from abc import ABC ,abstractmethod
class Appliance(ABC):
    @abstractmethod
    def start(self):
        pass 

    @abstractmethod
    def stop(self):
        pass 
    
    @abstractmethod
    def duration(self):
        pass 

class Fan(Appliance):
    def __init__(self,duration):
        
        self.__duration = duration
    def start(self):
        print("Fan is turend on",end=" ")
        print(f"For the duration of {self.__duration}")
        
    def duration(self):
        for i in range(self.__duration):
            print(f"\rRunning{'.' * (i + 1)}", end="", flush=True)
            time.sleep(10)
    def stop(self):
        print("Fan is turned off ")

class AC(Appliance):
    def __init__(self,duration):
        
        self.__duration = duration
    def start(self):
        print("AC is turend on",end=" ")
        print(f"For the duration of {self.__duration}")
        
    def duration(self):
        time.sleep(self.__duration)
    def stop(self):
        print("AC is turned off ")
class WashingMachine(Appliance):
    def __init__(self,duration):
        
        self.__duration = duration
    def start(self):
        print("Washing Machine is turend on",end=" ")
        print(f"For the duration of {self.__duration}")
        
    def duration(self):
        time.sleep(self.__duration)
    def stop(self):
        print("Washing Machine is turned off ")

print("=====================Fan Automatino====================")
f = Fan(7)
f.start()
f.duration()
f.stop()
print("\n=====================AC Automatino====================")
a = AC(10)
a.start()
a.duration()
a.stop()
print("\n==================Washing Machine Automatino====================")
wm = WashingMachine(20)
wm.start()
wm.duration()
wm.stop()