import asyncio


async def calculate_bonus(grade):
    return min(grade + 5, 100)


async def main():
    coro = calculate_bonus(80)
    print(f"Object type: {'coroutine' if asyncio.iscoroutine(coro) else type(coro)}")
    assert asyncio.iscoroutine(coro)

    result = await coro
    print(f"Grade with bonus: {result}")
    assert result == 85


if __name__ == "__main__":
    asyncio.run(main())