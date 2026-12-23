"""repo_expiry.py - fails if a committed certificate expires within N days."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography import x509

def expiring(root, days=30, now=None):
    limit = (now or datetime.now(timezone.utc)) + timedelta(days=days)
    found = []
    for path in Path(root).rglob("*"):
        if path.suffix.lower() not in (".pem", ".crt", ".cer"):
            continue
        data = path.read_bytes()
        if b"BEGIN CERTIFICATE" not in data:
            continue
        for cert in x509.load_pem_x509_certificates(data):
            if cert.not_valid_after_utc < limit:
                found.append((str(path), cert.not_valid_after_utc.date()))
    return found

if __name__ == "__main__":
    problems = expiring(sys.argv[1] if len(sys.argv) > 1 else ".")
    for path, when in problems:
        print(f"{path} expires {when}")
    sys.exit(1 if problems else 0)
