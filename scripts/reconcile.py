"""reconcile.py - compares inventory fingerprints with a scan.

Both files: CSV with host,port,fingerprint columns.
"""
import csv
import sys

def index(rows):
    return {(r["host"], str(r["port"])): r["fingerprint"].lower() for r in rows}

def diff(inventory, scan):
    inv, seen = index(inventory), index(scan)
    return {
        "unlisted": sorted(set(seen) - set(inv)),
        "missing": sorted(set(inv) - set(seen)),
        "changed": sorted(k for k in set(inv) & set(seen) if inv[k] != seen[k]),
    }

if __name__ == "__main__":
    with open(sys.argv[1]) as a, open(sys.argv[2]) as b:
        result = diff(list(csv.DictReader(a)), list(csv.DictReader(b)))
    for kind, items in result.items():
        for host, port in items:
            print(f"{kind}: {host}:{port}")
