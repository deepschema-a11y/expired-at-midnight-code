"""preflight.py - checks a certificate, key and name list before deployment.

Usage: preflight.py fullchain.pem privkey.pem name [name ...]
Needs the cryptography package.
"""
import sys
from datetime import datetime, timezone
from cryptography import x509
from cryptography.hazmat.primitives import serialization

def public_der(key):
    return key.public_bytes(serialization.Encoding.DER,
                            serialization.PublicFormat.SubjectPublicKeyInfo)

def covers(pattern, name):
    if pattern.startswith("*."):
        head, _, rest = name.partition(".")
        return bool(head) and rest == pattern[2:]
    return pattern == name

def problems(chain_pem, key_pem, names, now=None):
    now = now or datetime.now(timezone.utc)
    chain = x509.load_pem_x509_certificates(chain_pem)
    leaf = chain[0]
    key = serialization.load_pem_private_key(key_pem, password=None)
    out = []
    if public_der(key.public_key()) != public_der(leaf.public_key()):
        out.append("key does not match certificate")
    if not leaf.not_valid_before_utc <= now < leaf.not_valid_after_utc:
        out.append("certificate is not currently valid")
    try:
        san = leaf.extensions.get_extension_for_class(x509.SubjectAlternativeName)
        have = san.value.get_values_for_type(x509.DNSName)
    except x509.ExtensionNotFound:
        have = []
    out += [f"name not covered: {n}" for n in names
            if not any(covers(p, n) for p in have)]
    if len(chain) < 2:
        out.append("no intermediate in chain file")
    elif leaf.issuer != chain[1].subject:
        out.append("second certificate is not the issuer of the first")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    with open(sys.argv[1], "rb") as c, open(sys.argv[2], "rb") as k:
        found = problems(c.read(), k.read(), sys.argv[3:])
    print("\n".join(found) or "ok")
    sys.exit(1 if found else 0)
