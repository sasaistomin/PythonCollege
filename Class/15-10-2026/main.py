# from multiprocessing import Process, Value

# def set_val(count, avg):
#     count.value = 15
#     avg.value = 9.5


# if __name__ == '__main__':
#     count = Value('i', 0)
#     avg = Value('d', 0.0)

#     child = Process(target=set_val, args=(count, avg))
#     child.start()
#     child.join()
#     print(count.value)
#     print(avg.value)


# from multiprocessing import Pool

# def cobe(x):
#     return x ** 3

# if __name__ == '__main__':
#     num = [3, 4, 12, 3]
#     with Pool(2) as pool:
#         cobes = pool.map(cobe, num)

#     print(cobes)

#     assert cobes == [27, 64, 1728, 27]



from multiprocessing import Pool
import time

def slow_square(x):
    time.sleep(0.2)
    return x * x

if __name__ == "__main__":
    numbers = [3, 6, 2, 9]
    with Pool(2) as pool:
        tasks = [pool.apply_async(slow_square, (n,)) for n in numbers]
        results = [t.get(timeout=5) for t in tasks]
    assert results == [9, 36, 4, 81]
    print(results) 




from multiprocessing import Pool

def multiply_pair(a, b):
    return a * b

if __name__ == "__main__":
    pairs = [(2, 3), (4, 5), (6, 7)]
    
    with Pool(3) as pool:
        result = pool.starmap(multiply_pair, pairs)
        
    assert result == [6, 20, 42]
    print("Результат успішно перевірено:", result)