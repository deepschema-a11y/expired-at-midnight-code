"""eku_check.py - reports which certificate files can be used as client certificates.

Usage: eku_check.py cert1.pem cert2.pem ...   (needs the cryptography package)
"""
import sys
from cryptography import x509
from cryptography.x509.oid import ExtendedKeyUsageOID as E

def usages(pem_bytes):
    cert = x509.load_pem_x509_certificate(pem_bytes)
    try:
        eku = cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value
    except x509.ExtensionNotFound:
        return set()
    names = {E.SERVER_AUTH: "serverAuth", E.CLIENT_AUTH: "clientAuth"}
    return {names.get(o, o.dotted_string) for o in eku}

if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path, "rb") as f:
            found = usages(f.read())
        note = "also a client certificate" if "clientAuth" in found else ""
        print(f"{path}: {', '.join(sorted(found)) or 'no EKU'} {note}")
