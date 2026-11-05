import asyncio
import time


async def fetch_grade(student_id, delay):
    await asyncio.sleep(delay)
    return {"id": student_id, "grade": 60 + student_id}


async def main():
    ids = [1, 2, 3]

    start = time.perf_counter()
    sequential = []
    for sid in ids:
        sequential.append(await fetch_grade(sid, 0.3))
    t_seq = time.perf_counter() - start

    start = time.perf_counter()
    concurrent = await asyncio.gather(*(fetch_grade(sid, 0.3) for sid in ids))
    t_con = time.perf_counter() - start

    print(f"Sequential: ~{t_seq:.2f} s")
    print(f"Concurrent: ~{t_con:.2f} s")
    grades = [r["grade"] for r in concurrent]
    print(f"Grades: {grades}")

    assert sequential == list(concurrent)
    assert grades == [61, 62, 63]
    assert t_con < t_seq


if __name__ == "__main__":
    asyncio.run(main())