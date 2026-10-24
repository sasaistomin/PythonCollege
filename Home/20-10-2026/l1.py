from multiprocessing import Pool

def add_bonus(grade):
    return min(grade + 5, 100)

def calculate_average(grades):
    return sum(grades) / len(grades)

def count_passed(grades):
    return sum(g >= 60 for g in grades)

if __name__ == "__main__":
    grades = [65, 80, 45, 90, 72, 55, 100, 38]
    with Pool(processes=3) as pool:
        updated = pool.map(add_bonus, grades)
        average = pool.apply(calculate_average, (updated,))
        async_res = pool.apply_async(count_passed, (updated,))
        print("Counting passed students started...")
        passed = async_res.get(timeout=5)
    print("Updated grades:", updated)
    print("Average grade:", average)
    print("Students who passed:", passed)