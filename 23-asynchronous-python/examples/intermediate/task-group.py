"""Intermediate: structure concurrent task lifetimes."""
import asyncio

async def work(value: int) -> int:
    await asyncio.sleep(0)
    return value * 2

async def main() -> None:
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(work(value)) for value in range(3)]
    print([task.result() for task in tasks])

if __name__ == "__main__":
    asyncio.run(main())
