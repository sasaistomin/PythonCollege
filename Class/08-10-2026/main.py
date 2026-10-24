# import os
# from multiprocessing import Process

# def print_name_and_pid():
#     from multiprocessing import current_process
#     print(f"Ім'я процесу: {current_process().name}, PID: {os.getpid()}")


# def print_square(n):
#     print(f"Квадрат числа {n} = {n ** 2}")


# if __name__ == "__main__":
#     p1 = Process(target=print_name_and_pid, name="Process-1")
#     p2 = Process(target=print_square, args=(12,), name="Process-2")

#     p1.start()
#     p2.start()

#     p1.join()
#     p2.join()

#     print("Обидва процеси завершено.")


# import os
# from multiprocessing import Process

# total = 0


# def child():
#     global total
#     total = 500
#     print(f"[child  PID={os.getpid()}] total = {total}")


# if __name__ == "__main__":
#     p = Process(target=child)
#     p.start()
#     p.join()
#     print(f"[parent PID={os.getpid()}] total = {total}")


# from multiprocessing import Process, Queue
# import os

# def calc(name, func, data, q):
#     result = func(data)
#     q.put((name, {'result': result, 'pid': os.getgid()}))


# def average(data):
#     return sum(data) / len(data)

# def even(data):
#     return len([x for x in data if x %2 != 0])

# def count(data):
#     return len([x for x in data if x % 2 != 0])

# if __name__ == "__main__":

#     data = [12, 5, 8, 21, 4, 16, 9, 30, 7, 14]

#     q = Queue()

#     jobs = [
#         Process(target=calc, args=("sum", sum, data, q)),
#         Process(target=calc, args=("average", average, data, q)),
#         Process(target=calc, args=("even", even, data, q)),
#         Process(target=calc, args=("count", count, data, q)),
#     ]

#     for p in jobs:
#         p.start()

#     for p in jobs:
#         p.join()

#     results = {}
#     while not q.empty():
#         name, value = q.get()
#         results[name] = value

#     print(results)




from multiprocessing import Process, Pipe

def cal(conn):
    num = conn.recv()
    result = {
        'sum': sum(num),
        'max': max(num),
        'min': min(num)
    }
    conn.send(result)
    conn.close()



if __name__ == '__main__':
    data = [4, 8, 20, 2]
    pConn, chilConn = Pipe()
    p = Process(target=cal, args=(chilConn,))
    p.start()
    pConn.send(data)
    result = pConn.recv()
    print(result)
    p.join()
    pConn.close()