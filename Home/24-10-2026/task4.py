import asyncio


async def check_exam(name):
    await asyncio.sleep(0.2)
    return f"Exam checked: {name}"


async def main():
    t1 = asyncio.create_task(check_exam("Python"))
    t2 = asyncio.create_task(check_exam("SQL"))
    print("Checks started...")

    results = await asyncio.gather(t1, t2)
    print(results)

    assert results == ["Exam checked: Python", "Exam checked: SQL"]
    assert t1.done() and t2.done()


if __name__ == "__main__":
    asyncio.run(main())