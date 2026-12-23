"""dns01_value.py - computes the DNS-01 TXT value from a token and account JWK."""
import base64
import hashlib
import json

REQUIRED = {"EC": ("crv", "kty", "x", "y"), "RSA": ("e", "kty", "n")}

def b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()

def thumbprint(jwk):
    subset = {k: jwk[k] for k in REQUIRED[jwk["kty"]]}
    canonical = json.dumps(subset, separators=(",", ":"), sort_keys=True)
    return b64(hashlib.sha256(canonical.encode()).digest())

def key_authorization(token, jwk):
    return f"{token}.{thumbprint(jwk)}"

def txt_value(token, jwk):
    return b64(hashlib.sha256(key_authorization(token, jwk).encode()).digest())
