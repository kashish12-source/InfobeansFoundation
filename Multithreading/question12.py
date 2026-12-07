# Q12. Demonstrate RLock

# Create a class BankAccount.

# Implement:
# - deposit()
# - withdraw()
# - display_balance()
# Make withdraw() call display_balance() internally.

# Use RLock to avoid deadlock when the same thread acquires the same lock again.

from threading import RLock, Thread
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
        self.__lock = RLock()

    def deposit(self,amount):
        self.__lock.acquire()

        self.__balance += amount
        print(f"The updated balance is : {self.__balance}")

        self.__lock.release()

    def display(self):
        self.__lock.acquire()
        return self.__balance
        self.__lock.release()

    def withdraw(self,amount):
        self.__lock.acquire()
        if amount > self.__balance:
            print("The amount is greater than the available balance ")
        else :
            self.__balance -= amount
            print("Withdraw successful")
            left= self.display()
            print(f"The amount left in the account is: {left}")

        self.__lock.release()

c = BankAccount(10000)
t1 =Thread(target=c.deposit,args=[40000])
t2 =Thread(target=c.withdraw,args=[20000])
t1.start()
t2.start()





    