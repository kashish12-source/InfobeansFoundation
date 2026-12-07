# Q15. Thread-safe shared counter

# Create a counter class with:
# - increment()
# - decrement()
# - get_value()
# Execute 10 threads, each performing 10,000 operations.

# Ensure the final result is correct using synchronization.

from threading import Thread, Lock

class Counter:
    def __init__(self):
        self.counter = 0
        self.lock = Lock()

    def increment(self):
        with self.lock:
            self.counter += 1

    def decrement(self):
        with self.lock:
            if self.counter > 0:
                self.counter -= 1

    def get_value(self):
        with self.lock:
            return self.counter


c = Counter()

def perform_operations():
    for _ in range(10000):
        c.increment()
        # c.decrement()

threads = []

for _ in range(10):
    th = Thread(target=perform_operations)
    threads.append(th)
    th.start()

for th in threads:
    th.join()

print("Final counter:", c.get_value())
