"""verify_served.py - checks that every address for a host serves one certificate.

Usage: verify_served.py host expected.pem [port]
"""
import hashlib
import socket
import ssl
import sys

def fingerprint_der(der):
    return hashlib.sha256(der).hexdigest()

def served(address, host, port, timeout=5):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    with socket.create_connection((address, port), timeout=timeout) as raw:
        with ctx.wrap_socket(raw, server_hostname=host) as tls:
            return fingerprint_der(tls.getpeercert(binary_form=True))

def addresses(host, port):
    info = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    return sorted({item[4][0] for item in info})

def stale(results, expected):
    return sorted(a for a, fp in results.items() if fp != expected)

if __name__ == "__main__":
    host, path = sys.argv[1], sys.argv[2]
    port = int(sys.argv[3]) if len(sys.argv) > 3 else 443
    pem = open(path).read()
    first = pem[pem.index("-----BEGIN"):pem.index("-----END CERTIFICATE-----") + 25]
    expected = fingerprint_der(ssl.PEM_cert_to_DER_cert(first))
    results = {}
    for address in addresses(host, port):
        try:
            results[address] = served(address, host, port)
        except OSError as e:
            results[address] = f"error: {e}"
    bad = stale(results, expected)
    print("all addresses current" if not bad else f"stale or failing: {bad}")
    sys.exit(1 if bad else 0)
