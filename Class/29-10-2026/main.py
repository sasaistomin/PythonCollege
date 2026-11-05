# from numpy import np

# a = np.arange(20).reshape(4, 5)

# r = [3,0,2]
# c = [4,2,1]
# a=[r,c]

# a[np.ix_([3, 1], [4, 0, 2])]
# a[np.array([3, 1])[:, None], [4, 0, 2]]
# a[[3, 1]][:, [4, 0, 2]]


# from numpy import np 

# gd = np.array([54,89,72,95,41])
# print(gd >= 70)
# print(gd[[3,1,3]])

# Додаткове завдання 4 — підвищена складність: Відбір оцінок за двома умовами
# Є матриця 4 учні × 5 оцінок. Виберіть оцінки від 70 до 90 включно лише у рядках учнів 1 і 3. 
# Окремо сформуйте таблицю їхніх оцінок за тестами 4, 1, 3 в заданому порядку.
# import random
# from numpy import np 
# gd = np.random.randint(1, 100)
# print(gd)


import numpy as np
s = np.array =([[100, 120, 80, 200],
                [150, 90, 110, 130],
                [60, 140, 170, 95]])

pb = np.array([0, 5, 10, 20])
sb = np.array([[10], [0], [5]])

w = s + pb + sb
f = np.where(w > 150, w * 0.9, w)
revent = f.sum(axis=1)

print(revent)