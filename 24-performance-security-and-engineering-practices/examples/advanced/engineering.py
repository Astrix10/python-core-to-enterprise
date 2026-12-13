"""Profile a deterministic workload and compare secure token generation."""
import cProfile
import secrets

def workload(limit: int) -> int:
    return sum(value * value for value in range(limit))

if __name__ == "__main__":
    cProfile.run("workload(100_000)")
    print("token:", secrets.token_urlsafe(16))
