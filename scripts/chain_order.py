"""chain_order.py - checks that each certificate in a bundle is issued by the next."""
import sys
from cryptography import x509

def broken_links(pem_bytes):
    chain = x509.load_pem_x509_certificates(pem_bytes)
    return [i for i in range(len(chain) - 1)
            if chain[i].issuer != chain[i + 1].subject]

if __name__ == "__main__":
    with open(sys.argv[1], "rb") as f:
        bad = broken_links(f.read())
    print("chain order ok" if not bad else f"wrong order after position(s) {bad}")
