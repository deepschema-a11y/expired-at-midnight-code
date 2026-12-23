"""renew_at.py - decides when to renew, from an ARI window or a lifetime fraction."""
import random
from datetime import datetime, timedelta, timezone

def renew_time(not_before, not_after, window=None, fraction=2 / 3, rng=random):
    if window:
        start, end = window
        return start + (end - start) * rng.random()
    return not_before + (not_after - not_before) * fraction

if __name__ == "__main__":
    issued = datetime(2027, 4, 1, tzinfo=timezone.utc)
    expires = issued + timedelta(days=100)
    print("fraction rule:", renew_time(issued, expires).date())
    window = (issued + timedelta(days=60), issued + timedelta(days=65))
    print("from ARI window:", renew_time(issued, expires, window).date())
