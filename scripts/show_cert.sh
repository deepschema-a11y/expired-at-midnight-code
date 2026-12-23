# show_cert.sh
# Prints subject, issuer, dates and names of the certificate a server presents.
set -euo pipefail
HOST="${1:?usage: show_cert.sh <host> [port]}"
PORT="${2:-443}"
openssl s_client -connect "$HOST:$PORT" -servername "$HOST" </dev/null 2>/dev/null |
  openssl x509 -noout -subject -issuer -startdate -enddate -serial \
    -ext subjectAltName,extendedKeyUsage
