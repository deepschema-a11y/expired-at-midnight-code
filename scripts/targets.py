"""targets.py - builds a target list from a DNS zone export.

zone.csv columns: name,type,value
"""
import csv
import sys

def targets(rows, ports=(443,)):
    names = sorted({r["name"].rstrip(".").lower() for r in rows
                    if r["type"] in ("A", "AAAA", "CNAME") and "*" not in r["name"]})
    return [f"{n}:{p}" for n in names for p in ports]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(targets(list(csv.DictReader(f)))))
