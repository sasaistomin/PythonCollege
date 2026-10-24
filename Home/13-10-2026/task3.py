import os
import queue
from multiprocessing import Process, Queue


def producer(q1, numbers):
    for n in numbers:
        q1.put(n)
    q1.put(None)


def worker(q1, q2):
    while True:
        try:
            n = q1.get(timeout=5)
        except queue.Empty:
            break
        if n is None:
            q2.put(None)
            break
        if n % 2 == 0:
            result = n ** 2
        else:
            result = n * 3
        q2.put({"original": n, "result": result, "worker_pid": os.getpid()})


def collector(q2):
    total = 0
    while True:
        try:
            item = q2.get(timeout=5)
        except queue.Empty:
            break
        if item is None:
            break
        print(f"{item['original']:<2} → {item['result']}")
        total += item["result"]
    print(f"\nTotal: {total}")


if __name__ == "__main__":
    q1 = Queue()
    q2 = Queue()

    p1 = Process(target=producer, args=(q1, [4, 7, 12, 15, 20, 23]))
    p2 = Process(target=worker, args=(q1, q2))
    p3 = Process(target=collector, args=(q2,))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()