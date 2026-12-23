# record_fingerprint.sh
# Deploy hook: appends the new certificate's fingerprint to a change log.
set -euo pipefail
: "${RENEWED_LINEAGE:?run as a certbot deploy hook}"
fp=$(openssl x509 -in "$RENEWED_LINEAGE/cert.pem" -noout -fingerprint -sha256 |
     cut -d= -f2 | tr -d ':' | tr 'A-F' 'a-f')
printf '%s,%s,%s\n' "$(date -u +%F)" "$(basename "$RENEWED_LINEAGE")" "${fp:0:32}" \
  >> /var/log/cert-changes.csv
