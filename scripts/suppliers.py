"""suppliers.py - lists supplier-held certificates and what each depends on."""
import csv
import sys
from datetime import date

def review_due(rows, today, days=365):
    out = []
    for r in rows:
        checked = r.get("last_confirmed") or ""
        if not checked or (today - date.fromisoformat(checked)).days > days:
            out.append(r["supplier"])
    return out

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print("\n".join(review_due(list(csv.DictReader(f)), date.today())))
