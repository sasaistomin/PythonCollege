import asyncio


async def get_score(student_id):
    await asyncio.sleep(0.05)
    if student_id == 3:
        raise ValueError("Student not found")
    return student_id * 10


async def slow_operation():
    await asyncio.sleep(1)
    return "done"


async def main():
    results = await asyncio.gather(
        *(get_score(i) for i in [1, 2, 3, 4]), return_exceptions=True
    )
    successes = [r for r in results if not isinstance(r, Exception)]
    errors = [r for r in results if isinstance(r, Exception)]

    print(f"Successful: {successes}")
    print(f"Errors: {len(errors)}")
    assert successes == [10, 20, 40]
    assert len(errors) == 1
    assert isinstance(errors[0], ValueError)

    try:
        await asyncio.wait_for(slow_operation(), timeout=0.1)
    except TimeoutError:
        print("Timeout exceeded")
    else:
        raise AssertionError("TimeoutError was not raised")


if __name__ == "__main__":
    asyncio.run(main())