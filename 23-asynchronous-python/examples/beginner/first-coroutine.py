"""Beginner: run a coroutine."""
import asyncio

async def greet() -> None:
    await asyncio.sleep(0)
    print("hello from asyncio")

if __name__ == "__main__":
    asyncio.run(greet())
