"""Run independent coroutines with structured task lifetime."""
import asyncio

async def fetch_label(label: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return label.upper()

async def main() -> None:
    async with asyncio.TaskGroup() as group:
        first = group.create_task(fetch_label("alpha", 0.02))
        second = group.create_task(fetch_label("beta", 0.01))
    print(first.result(), second.result())

if __name__ == "__main__":
    asyncio.run(main())
