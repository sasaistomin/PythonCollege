import os
import time
from multiprocessing import Process


def worker(name, number, pause):
    print(f"{name} | PID: {os.getpid()} | square: {number ** 2}")
    time.sleep(pause)
    print(f"{name} | finished")


if __name__ == "__main__":
    tasks = [("A", 4, 2), ("B", 7, 1), ("C", 10, 3)]

    processes = []
    for name, number, pause in tasks:
        p = Process(target=worker, args=(name, number, pause))
        p.start()
        processes.append((name, p))

    for name, p in processes:
        p.join()

    for name, p in processes:
        print(f"{name}: exitcode={p.exitcode}")
        assert p.exitcode == 0