from multiprocessing import Process, Queue, Pipe, Value, Lock

def worker(n, q, c, lock):
    q.put((n, n ** 3))
    with lock:
        c.value += 1

def avg_worker(conn):
    values = conn.recv()
    conn.send(sum(values) / len(values))
    conn.close()

if __name__ == "__main__":
    q, c, lock = Queue(), Value("i", 0), Lock()
    ps = [Process(target=worker, args=(n, q, c, lock)) for n in (2, 3, 4, 5)]
    for p in ps:
        p.start()
    results = dict(q.get(timeout=3) for _ in ps)
    for p in ps:
        p.join()

    parent, child = Pipe()
    p = Process(target=avg_worker, args=(child,))
    p.start()
    child.close()
    parent.send(list(results.values()))
    avg = parent.recv()
    parent.close()
    p.join()

    print(results, avg, c.value)