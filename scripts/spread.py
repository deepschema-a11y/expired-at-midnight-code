"""spread.py - gives each name a stable renewal day inside its safe window."""
import hashlib

def renewal_day(name, lifetime_days, earliest=0.5, latest=0.66):
    h = int.from_bytes(hashlib.sha256(name.encode()).digest()[:4], "big")
    share = earliest + (latest - earliest) * (h / 0xFFFFFFFF)
    return int(lifetime_days * share)

if __name__ == "__main__":
    for n in ("api.example.com", "www.example.com", "mail.example.com"):
        print(n, renewal_day(n, 100))
