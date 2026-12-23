"""summarize.py - counts installations by renewal method and time to expiry.

inventory.csv columns: host,port,names,not_after,owner,method
"""
import csv
import sys
from collections import Counter
from datetime import date

def bucket(days):
    if days < 0:
        return "expired"
    if days <= 14:
        return "0-14 days"
    if days <= 45:
        return "15-45 days"
    return "46+ days"

def summarize(rows, today):
    table = Counter()
    for r in rows:
        left = (date.fromisoformat(r["not_after"][:10]) - today).days
        table[(r["method"] or "unknown", bucket(left))] += 1
    return table

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        table = summarize(list(csv.DictReader(f)), date.today())
    for (method, age), n in sorted(table.items()):
        print(f"{method:<22}{age:<12}{n}")
