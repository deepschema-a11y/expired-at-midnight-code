"""make_lab_certs.py - builds a throwaway root and leaf certificates for testing.

Needs the cryptography package. Never trust this root on a real system.
"""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID

def name(cn):
    return x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, cn)])

def build(subject, issuer, pub, signer, start, days, ca=False, sans=()):
    b = (x509.CertificateBuilder().subject_name(name(subject))
         .issuer_name(name(issuer)).public_key(pub)
         .serial_number(x509.random_serial_number())
         .not_valid_before(start).not_valid_after(start + timedelta(days=days))
         .add_extension(x509.BasicConstraints(ca=ca, path_length=None), True))
    if sans:
        b = b.add_extension(x509.SubjectAlternativeName(
            [x509.DNSName(s) for s in sans]), False)
        b = b.add_extension(x509.ExtendedKeyUsage(
            [ExtendedKeyUsageOID.SERVER_AUTH]), False)
    return b.sign(signer, hashes.SHA256())

def main(out="lab"):
    out = Path(out)
    out.mkdir(exist_ok=True)
    now = datetime.now(timezone.utc)
    root_key = ec.generate_private_key(ec.SECP256R1())
    root = build("Lab Root", "Lab Root", root_key.public_key(), root_key,
                 now - timedelta(days=1), 30, ca=True)
    pem = serialization.Encoding.PEM
    (out / "root.pem").write_bytes(root.public_bytes(pem))
    for label, age, life in (("healthy", 5, 100), ("renew-due", 70, 100),
                             ("expired", 101, 100)):
        key = ec.generate_private_key(ec.SECP256R1())
        host = f"{label}.lab.example"
        leaf = build(host, "Lab Root", key.public_key(), root_key,
                     now - timedelta(days=age), life, sans=[host])
        (out / f"{label}.pem").write_bytes(leaf.public_bytes(pem))
        key_path = out / f"{label}.key"
        key_path.write_bytes(key.private_bytes(
            pem, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        key_path.chmod(0o600)
    print(f"wrote lab certificates to {out}/")

if __name__ == "__main__":
    main(*sys.argv[1:2])
