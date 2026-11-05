import asyncio


async def load_student(name, delay):
    await asyncio.sleep(delay)
    print(f"Finished: {name}")
    return name


async def main():
    results = await asyncio.gather(
        load_student("Anna", 0.3),
        load_student("Bohdan", 0.1),
        load_student("Olena", 0.2),
    )
    print(f"Results: {results}")
    assert results == ["Anna", "Bohdan", "Olena"]


if __name__ == "__main__":
    asyncio.run(main())