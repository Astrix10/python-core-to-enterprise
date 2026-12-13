"""Runnable example: Asynchronous Python."""

import asyncio
async def worker(name):
    await asyncio.sleep(0.01)
    return f'done: {name}'
async def main():
    print(await asyncio.gather(worker('A'), worker('B')))
asyncio.run(main())
