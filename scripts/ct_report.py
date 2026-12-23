"""ct_report.py - summarizes a saved crt.sh JSON result for a domain.

Get the file with:  curl -s 'https://crt.sh/?q=example.com&output=json' > ct.json
"""
import json
import sys
from datetime import date

def current(entries, today):
    seen = {}
    for e in entries:
        if date.fromisoformat(e["not_after"][:10]) < today:
            continue
        for name in e["name_value"].split("\n"):
            key = (name.lower(), e["issuer_name"])
            seen[key] = max(seen.get(key, ""), e["not_after"][:10])
    return sorted((exp, name, issuer) for (name, issuer), exp in seen.items())

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        for exp, name, issuer in current(json.load(f), date.today()):
            print(f"{exp}  {name:<40} {issuer[:60]}")
