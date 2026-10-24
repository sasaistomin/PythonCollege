import threading
import shutil
import os
import time

src = input("Існуюча директорія: ")
dst = input("Нова директорія: ")

def copy():
    start = time.time()
    shutil.copytree(src, dst)
    print("Файлів: ", sum(len(files) for _, _, files in os.walk(dst)))
    print("Час: ", round(time.time() - start, 2), "с")

t = threading.Thread(target=copy)
t.start()
t.join()