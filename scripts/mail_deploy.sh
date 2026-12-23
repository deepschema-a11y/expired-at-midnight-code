# mail_deploy.sh
# Certbot deploy hook for a host running Postfix and Dovecot.
set -euo pipefail
: "${RENEWED_LINEAGE:?run as a certbot deploy hook}"
postfix check
systemctl reload postfix
doveconf -n >/dev/null
systemctl reload dovecot
for p in "25 smtp" "587 smtp" "143 imap"; do
  set -- $p
  live=$(openssl s_client -connect "localhost:$1" -starttls "$2" </dev/null 2>/dev/null |
         openssl x509 -noout -fingerprint -sha256)
  disk=$(openssl x509 -in "$RENEWED_LINEAGE/cert.pem" -noout -fingerprint -sha256)
  [ "$live" = "$disk" ] || { echo "port $1 still serves the old certificate"; exit 1; }
done
