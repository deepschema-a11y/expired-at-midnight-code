"""tls_clients.py - counts TLS versions and missing SNI in the log above."""
import re
import sys
from collections import Counter

LINE = re.compile(r'^(\S+) (\S+) (\S+) "([^"]*)" "([^"]*)"')

def tally(lines):
    versions, no_sni = Counter(), set()
    for line in lines:
        m = LINE.match(line)
        if not m:
            continue
        addr, proto, _, sni, _ = m.groups()
        versions[proto] += 1
        if sni in ("", "-"):
            no_sni.add(addr)
    return versions, sorted(no_sni)

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        versions, no_sni = tally(f)
    print(dict(versions))
    print("clients without SNI:", ", ".join(no_sni) or "none")
