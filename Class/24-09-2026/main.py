# import threading
# import time
# def task(name): 
#     for i in range(5):
#         print(name, i)
#         time.sleep(1)

# t1 = threading.Thread(target=task, args=('A',))
# t2 = threading.Thread(target=task, args=('B',))

# t1.start()
# t2.start()

# t1.join()
# t2.join()
# print('Fin')


# import random
# import threading
# import time

# def random_list(length, start, stop):
#     l = []
#     for i in range(length):
#         l.append(random.randint(start, stop))
#     return l

# def minimum(numbers):
#     min_num = numbers[0]

#     for number in numbers:
#         if number < min_num:
#             min_num = number
#     print(min_num)
#     return min_num

# def maximum(numbers):
#     max_num = numbers[0]

#     for number in numbers:
#         if  number < max_num:
#             max_num = number
#     print(max_num)
#     return max_num


# Завдання 3
# Користувач вводить з клавіатури шлях до файлу, що містить набір чисел. Після чого запускаються два потоки. 
# Перший потік створює новий файл, в який запише лише парні елементи списку. Другий потік створює новий файл, в який запише лише непарні елементи списку. 
# Кількість парних і непарних елементів виводиться на екран.

# import random
# import threading
# import time

# def file_open():
#     file = open('text.txt', 'w')



# def even():
#     l = []
#     for i in range(10):
#         # Генерируем 10 случайных чисел, но оставляем только ЧЕТНЫЕ случайные числа
#         numbers = [num for _ in range(10) if (num := random.randint(1, 10)) % 2 == 0]
#         l.append(numbers)
#     return l

# result = even()
# print(result)

import tkinter as tk
import threading
import time


# -------------------------
# Довга задача
# -------------------------

def long_task():
    for i in range(1, 11):
        print("Обчислення:", i)
        time.sleep(1)

    print("Обчислення завершено!")


def start_task():
    if use_thread.get():
        # З ПОТОКОМ
        thread = threading.Thread(target=long_task)
        thread.start()
    else:
        # БЕЗ ПОТОКУ
        long_task()


# -------------------------
# Кнопка-лічильник
# -------------------------

def button_click():
    counter.set(counter.get() + 1)


# -------------------------
# DAEMON-ПОТІК
# Рахує час роботи програми
# -------------------------

seconds = 0


def timer():
    global seconds

    while True:
        time.sleep(1)

        seconds += 1

        print("Програма працює:", seconds, "сек.")


# -------------------------
# GUI
# -------------------------

root = tk.Tk()
root.title("Потоки vs без потоків")
root.geometry("400x350")


# Перемикач режиму

use_thread = tk.BooleanVar(value=False)

tk.Checkbutton(
    root,
    text="Використовувати окремий потік",
    variable=use_thread
).pack(pady=20)


# Запуск довгої задачі

tk.Button(
    root,
    text="Запустити обчислення (10 секунд)",
    command=start_task
).pack(pady=10)


# Лічильник натискань

counter = tk.IntVar(value=0)

tk.Label(
    root,
    textvariable=counter,
    font=("Arial", 30)
).pack(pady=10)

tk.Button(
    root,
    text="Натискай мене!",
    command=button_click
).pack(pady=10)


# -------------------------
# Запускаємо daemon
# -------------------------

daemon = threading.Thread(
    target=timer,
    daemon=True
)

daemon.start()


# -------------------------
# Запуск GUI
# -------------------------

root.mainloop()