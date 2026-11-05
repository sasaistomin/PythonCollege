import asyncio

grades = [65, 80, 45, 90, 72, 55, 100, 38]


async def add_bonus(grade):
    await asyncio.sleep(0.05)
    bonus = 10 if grade < 60 else 5
    return min(grade + bonus, 100)


async def calculate_average(grades):
    await asyncio.sleep(0.05)
    return sum(grades) / len(grades)


async def count_passed(grades):
    await asyncio.sleep(0.05)
    return sum(1 for g in grades if g >= 60)


async def count_excellent(grades):
    await asyncio.sleep(0.05)
    return sum(1 for g in grades if g >= 90)


async def main():
    updated = list(await asyncio.gather(*(add_bonus(g) for g in grades)))

    average = await calculate_average(updated)

    passed_task = asyncio.create_task(count_passed(updated))
    excellent_task = asyncio.create_task(count_excellent(updated))
    print("Analysis started...")
    passed = await passed_task
    excellent = await excellent_task

    failed = len(updated) - passed

    print(f"Updated grades: {updated}")
    print(f"Average grade: {average}")
    print(f"Passed: {passed}")
    print(f"Excellent: {excellent}")
    print(f"Failed: {failed}")

    assert updated == [70, 85, 55, 95, 77, 65, 100, 48]
    assert len(updated) == len(grades)
    assert all(g <= 100 for g in updated)
    assert average == 74.375
    assert passed == 6 and excellent == 2 and failed == 2
    assert passed + failed == len(updated)


if __name__ == "__main__":
    asyncio.run(main())