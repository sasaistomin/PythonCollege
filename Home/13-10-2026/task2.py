import queue
from multiprocessing import Process, Queue


def total(data):
    result = 0
    for x in data:
        result += x
    return result


def average(data):
    return total(data) / len(data)


def count_greater_than_10(data):
    count = 0
    for x in data:
        if x > 10:
            count += 1
    return count


def even_sum(data):
    result = 0
    for x in data:
        if x % 2 == 0:
            result += x
    return result


def calc(name, func, data, q):
    q.put((name, func(data)))


if __name__ == "__main__":
    data = [12, 5, 8, 21, 4, 16, 9, 30, 7, 14]
    q = Queue()

    jobs = [
        ("sum", total),
        ("average", average),
        ("greater_than_10", count_greater_than_10),
        ("even_sum", even_sum),
    ]

    processes = []
    for name, func in jobs:
        p = Process(target=calc, args=(name, func, data, q))
        p.start()
        processes.append(p)

    results = {}
    for _ in range(4):
        try:
            name, result = q.get(timeout=5)
            results[name] = result
        except queue.Empty:
            print("Результат не прийшов за 5 секунд")

    for p in processes:
        p.join()

    print(results)