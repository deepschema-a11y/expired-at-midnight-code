"""silent_hosts.py - finds hosts whose renewal job has not reported recently."""
from datetime import datetime, timedelta, timezone

def silent(lines, expected_hosts, now=None, max_age=timedelta(hours=36)):
    now = now or datetime.now(timezone.utc)
    last = {}
    for line in lines:
        when, host, status = line.split()
        stamp = datetime.fromisoformat(when.replace("Z", "+00:00"))
        if status == "ok":
            last[host] = max(last.get(host, stamp), stamp)
    return sorted(h for h in expected_hosts
                  if h not in last or now - last[h] > max_age)

if __name__ == "__main__":
    import sys
    with open(sys.argv[1]) as log, open(sys.argv[2]) as hosts:
        print("\n".join(silent(log, hosts.read().split())))
