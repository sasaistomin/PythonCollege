import threading
import random
import math

path = input("Шлях до файлу: ")
event = threading.Event()

def fill():
    with open(path, "w") as f:
        f.write("".join(str(random.randint(1, 20)) for _ in range(10)))
    event.set()

def primes():
    event.wait()
    with open(path) as f:
        nums = list(map(int, f.read().split()))
    result = [n for n in nums if n > 1 and all(n % i for i in range(2, int(n**0.5) + 1))]
    with open("primes.txt", "w") as f:
        f.write(str(result))
    print("Простих чисел:", len(result))

def factorials():
    event.wait()
    with open(path) as f:
        nums = list(map(int, f.read().split()))
    with open("factorials.txt", "w") as f:
        for n in nums:
            f.write(f"{n}! = {math.factorial(n)}\n")
    print("Факторіалів: ", len(nums))

threads = [
    threading.Thread(target=fill),
    threading.Thread(target=primes),
    threading.Thread(target=factorials)
]

for t in threads:
    t.start()
for t in threads:
    t.join()