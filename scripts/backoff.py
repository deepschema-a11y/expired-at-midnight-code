"""backoff.py - retry delays that grow, with jitter, and give up in time."""
import random

def delays(attempts=6, base=60, cap=6 * 3600, rng=random):
    for i in range(attempts):
        ceiling = min(cap, base * 4 ** i)
        yield rng.uniform(ceiling / 2, ceiling)

if __name__ == "__main__":
    for n, d in enumerate(delays(), 1):
        print(f"attempt {n}: wait about {d / 60:.0f} min")
