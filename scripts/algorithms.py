"""algorithms.py - counts key types across a folder of certificates.

Usage: algorithms.py folder      (needs the cryptography package)
"""
import sys
from collections import Counter
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import ec, rsa

def kind(cert):
    key = cert.public_key()
    if isinstance(key, rsa.RSAPublicKey):
        return f"RSA-{key.key_size}"
    if isinstance(key, ec.EllipticCurvePublicKey):
        return f"EC-{key.curve.name}"
    return type(key).__name__

def count(folder):
    total = Counter()
    for path in Path(folder).glob("*.pem"):
        total[kind(x509.load_pem_x509_certificate(path.read_bytes()))] += 1
    return total

if __name__ == "__main__":
    for name, n in count(sys.argv[1]).most_common():
        print(f"{n:>5}  {name}")
