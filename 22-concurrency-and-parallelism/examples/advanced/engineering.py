"""Use a bounded thread pool for independent blocking-style tasks."""
from concurrent.futures import ThreadPoolExecutor

def normalize(value: str) -> str:
    return value.strip().casefold()

def main() -> None:
    inputs = [" Python ", "CORE", "  Concurrency"]
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(normalize, inputs))
    print(results)

if __name__ == "__main__":
    main()
