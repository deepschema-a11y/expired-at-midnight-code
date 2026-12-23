"""policy_check.py - flags inventory rows that break simple policy rules.

Columns: host,owner,method,issuer,exception_until
"""
import csv
import sys
from datetime import date

APPROVED = ("Let's Encrypt", "Example CA", "Northmill Internal")

def violations(row, today):
    until = row.get("exception_until") or ""
    if until and date.fromisoformat(until) >= today:
        return []
    out = []
    if not row.get("owner"):
        out.append("no owner")
    if row.get("method") != "auto-verified":
        out.append("renewal not verified automatic")
    if not any(a in row.get("issuer", "") for a in APPROVED):
        out.append("issuer not approved")
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for row in csv.DictReader(f):
            found = violations(row, date.today())
            if found:
                print(f"{row['host']}: {'; '.join(found)}")
