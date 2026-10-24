import threading
import time


class Bank:
    def __init__(self):
        self.balance = 1000
        self.bank_open = threading.Event()     
        self.cashiers = threading.Semaphore(3)    
        self.balance_lock = threading.Lock()     
        self.rlock = threading.RLock()          

    def show_balance(self):
        with self.rlock:                          
            print("Баланс:", self.balance)

    def deposit(self, amount):
        with self.rlock:
            with self.balance_lock:
                self.balance += amount
            self.show_balance()

    def client(self, number):
        self.bank_open.wait()
        with self.cashiers:
            print(f"Клієнт {number} підійшов до каси")
            time.sleep(0.5)
            self.deposit(100)
            print(f"Клієнт {number} обслужений")


bank = Bank()

threads = []
for i in range(10):
    t = threading.Thread(target=bank.client, args=(i + 1,))
    threads.append(t)
    t.start()

time.sleep(2)
print("Банк відкрито")
bank.bank_open.set()

for t in threads:
    t.join()

print("Підсумковий баланс:", bank.balance)
assert bank.balance == 2000