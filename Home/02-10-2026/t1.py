import threading
import random

numbers = []
event = threading.Event()

def fill():
    numbers.extend(random.randint(1, 100) for _ in range(10))
    event.set()

def calc_sum():
    event.wait()
    print("Сума: ", sum(numbers))

def calc_avg():
    event.wait()
    print("Середнє: ", sum(numbers) / len(numbers))

t1 = threading.Thread(target=fill)
t2 = threading.Thread(target=calc_sum)
t3 = threading.Thread(target=calc_avg)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Список: ", numbers)