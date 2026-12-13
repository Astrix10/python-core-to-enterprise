"""Intermediate: protect a compound state update."""
from threading import Lock, Thread

counter = 0
lock = Lock()

def increment_many() -> None:
    global counter
    for _ in range(10_000):
        with lock:
            counter += 1

if __name__ == "__main__":
    workers = [Thread(target=increment_many) for _ in range(4)]
    for worker in workers: worker.start()
    for worker in workers: worker.join()
    print(counter)
