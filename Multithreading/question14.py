# Q14. Thread-safe ticket booking

# Create a TicketBooking class.
# - Total available tickets = 10.
# - Create 20 customer threads.
# - Each customer attempts to book one ticket.
# - Only 10 customers should successfully book tickets.
# Use Lock.

from threading import Lock, Thread
class TicketBooking:
    def __init__(self):
        self.__avail= 10
        self.__lock = Lock()
    
    def booking(self):
        self.__lock.acquire()
        if 0 < self.__avail <=10 :
            self.__avail -= 1
            print("Your ticket is booked")
        else:
            print("Tickets are not available")
        self.__lock.release()

t = TicketBooking()
for i in range(1,21):
    th = Thread(target= t.booking)
    th.start()

