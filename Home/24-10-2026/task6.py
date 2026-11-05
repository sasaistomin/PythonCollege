import asyncio


async def producer(queue):
    for number in [2, 4, 6, 8, 10]:
        await queue.put(number)


async def consumer(queue, results):
    while True:
        number = await queue.get()
        try:
            await asyncio.sleep(0.05)
            results.append(number ** 2)
        finally:
            queue.task_done()


async def main():
    queue = asyncio.Queue(maxsize=2)
    results = []

    consumers = [
        asyncio.create_task(consumer(queue, results)) for _ in range(2)
    ]

    await producer(queue)
    await queue.join()

    for c in consumers:
        c.cancel()
    await asyncio.gather(*consumers, return_exceptions=True)

    print(f"Squares (sorted): {sorted(results)}")
    print("Queue processed")
    assert sorted(results) == [4, 16, 36, 64, 100]


if __name__ == "__main__":
    asyncio.run(main())