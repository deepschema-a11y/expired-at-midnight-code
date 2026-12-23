"""progress.py - share of installations that renew automatically and are verified."""
import csv
import sys
from collections import Counter

def share(rows):
    c = Counter(r["method"] or "unknown" for r in rows)
    total = sum(c.values())
    return (c["auto-verified"] / total if total else 0.0), c

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        fraction, counts = share(list(csv.DictReader(f)))
    print(f"verified automatic: {fraction:.0%}")
    for method, n in counts.most_common():
        print(f"  {method:<18}{n}")
