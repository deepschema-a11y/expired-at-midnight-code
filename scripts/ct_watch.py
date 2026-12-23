"""ct_watch.py - reports certificates in a crt.sh JSON file not seen before.

Usage: ct_watch.py result.json seen.txt
"""
import json
import sys
from pathlib import Path

def new_entries(entries, seen):
    out = {}
    for e in entries:
        serial = e["serial_number"].lower()
        if serial not in seen:
            out[serial] = (e["name_value"].replace("\n", " "), e["issuer_name"])
    return out

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    path = Path(sys.argv[2])
    seen = set(path.read_text().split()) if path.exists() else set()
    found = new_entries(data, seen)
    for serial, (names, issuer) in found.items():
        print(f"NEW {serial[:16]} {names} | {issuer[:50]}")
    path.write_text("\n".join(sorted(seen | set(found))))
