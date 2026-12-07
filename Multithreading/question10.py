# Q10. Implement Lock

# Create a bank account class with:
# balance = 10000



# Create two threads:
# - Thread 1 withdraws ₹7000.
# - Thread 2 withdraws ₹5000.
# Use Lock to prevent inconsistent balance updates.


from threading import Thread,Lock
class Account:
    def __init__(self):
        self.lock = Lock()
        self.__balance = 10000
    def withdraw(self,amount):
        self.lock.acquire()

        if amount>self.__balance:
            print("The amount in your account is not enough to be withdrawl")
        elif amount<=self.__balance:
            self.__balance = self.__balance - amount
            print(f"The amount is withdrawl successfully and the balance left is : {self.__balance}")
        self.lock.release()


a =Account()
t1 = Thread(target = a.withdraw, args=[7000])

t2 = Thread(target = a.withdraw, args=[5000])       

t1.name = "t1"
t2.name = "t2"

t1.start()
t2.start()
