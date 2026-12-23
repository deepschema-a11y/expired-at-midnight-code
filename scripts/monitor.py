"""monitor.py - probes endpoints and prints a graded result for each.

endpoints.txt lines: host[:port]     Needs the cryptography package.
"""
import json
import socket
import ssl
import sys
from datetime import datetime, timezone
from cryptography import x509

def probe(host, port, timeout=8):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=timeout) as raw:
        with ctx.wrap_socket(raw, server_hostname=host) as tls:
            return tls.getpeercert(binary_form=True)

def grade(cert, now):
    start, end = cert.not_valid_before_utc, cert.not_valid_after_utc
    left = (end - now) / (end - start)
    if left <= 0.10:
        return "page"
    if left <= 0.20:
        return "urgent"
    if left <= 0.30:
        return "ticket"
    return "ok"

def check(target, getter=probe, now=None):
    host, _, port = target.partition(":")
    now = now or datetime.now(timezone.utc)
    try:
        cert = x509.load_der_x509_certificate(getter(host, int(port or 443)))
    except ssl.SSLCertVerificationError as e:
        return {"target": target, "status": "page", "reason": e.verify_message}
    except OSError as e:
        return {"target": target, "status": "unreachable", "reason": str(e)}
    return {"target": target, "status": grade(cert, now),
            "expires": cert.not_valid_after_utc.isoformat()}

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        targets = [l.strip() for l in f if l.strip() and l[0] != "#"]
    results = [check(t) for t in targets]
    print(json.dumps(results, indent=1))
    sys.exit(1 if any(r["status"] != "ok" for r in results) else 0)
