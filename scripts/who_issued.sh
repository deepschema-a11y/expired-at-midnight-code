# who_issued.sh
# Run from two networks and compare: an inspection proxy changes the issuer.
openssl s_client -connect "$1:443" -servername "$1" </dev/null 2>/dev/null |
  openssl x509 -noout -issuer -fingerprint -sha256
