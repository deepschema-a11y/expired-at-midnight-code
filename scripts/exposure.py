"""exposure.py - flags systems whose data outlives the planning horizon.

systems.csv columns: system,secrecy_years,years_to_upgrade
"""
import csv
import sys

def exposed(rows, horizon=10):
    out = []
    for r in rows:
        total = float(r["secrecy_years"]) + float(r["years_to_upgrade"])
        if total > horizon:
            out.append((total - horizon, r["system"]))
    return [s for _, s in sorted(out, reverse=True)]

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(exposed(list(csv.DictReader(f)))))
