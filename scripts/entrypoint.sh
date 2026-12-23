# entrypoint.sh
# Refuses to start with a missing or nearly expired certificate.
set -euo pipefail
CERT="${TLS_CERT:-/tls/fullchain.pem}"
MIN="${MIN_SECONDS:-259200}"
[ -s "$CERT" ] || { echo "no certificate at $CERT" >&2; exit 1; }
openssl x509 -in "$CERT" -noout -checkend "$MIN" >/dev/null ||
  { echo "certificate expires within $MIN seconds" >&2; exit 1; }
exec "$@"
