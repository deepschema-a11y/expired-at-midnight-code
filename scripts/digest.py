"""digest.py - summarizes monitor.py JSON output, worst first."""
import json
import sys

ORDER = ["page", "urgent", "unreachable", "ticket", "ok"]

def digest(results):
    rows = sorted(results, key=lambda r: (ORDER.index(r["status"]), r["target"]))
    counts = {s: sum(r["status"] == s for r in rows) for s in ORDER}
    lines = [", ".join(f"{s}: {n}" for s, n in counts.items() if n)]
    lines += [f"{r['status']:<12}{r['target']}" for r in rows if r["status"] != "ok"]
    return "\n".join(lines)

if __name__ == "__main__":
    print(digest(json.load(sys.stdin)))
