"""scan.py - records the certificate presented on each host and port.

targets.txt lines: host[:port]     Writes CSV to standard output.
"""
import csv
import socket
import ssl
import sys
from concurrent.futures import ThreadPoolExecutor
from cryptography import x509
from cryptography.hazmat.primitives import hashes

FIELDS = ["host", "port", "names", "issuer", "not_after", "fingerprint", "error"]

def fetch(host, port, timeout=5):
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    with socket.create_connection((host, port), timeout=timeout) as raw:
        with ctx.wrap_socket(raw, server_hostname=host) as tls:
            return tls.getpeercert(binary_form=True)

def describe(der):
    cert = x509.load_der_x509_certificate(der)
    try:
        san = cert.extensions.get_extension_for_class(x509.SubjectAlternativeName)
        names = san.value.get_values_for_type(x509.DNSName)
    except x509.ExtensionNotFound:
        names = []
    return {"names": " ".join(names),
            "issuer": cert.issuer.rfc4514_string(),
            "not_after": cert.not_valid_after_utc.date().isoformat(),
            "fingerprint": cert.fingerprint(hashes.SHA256()).hex()[:32]}

def check(target, getter=fetch):
    host, _, port = target.partition(":")
    row = {"host": host, "port": int(port or 443)}
    try:
        row.update(describe(getter(host, row["port"])))
    except Exception as e:
        row["error"] = type(e).__name__
    return row

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        targets = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    out = csv.DictWriter(sys.stdout, fieldnames=FIELDS)
    out.writeheader()
    with ThreadPoolExecutor(max_workers=20) as pool:
        out.writerows(pool.map(check, targets))
