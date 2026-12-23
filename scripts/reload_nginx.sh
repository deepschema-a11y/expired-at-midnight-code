# reload_nginx.sh - place in /etc/letsencrypt/renewal-hooks/deploy/
set -euo pipefail
nginx -t
systemctl reload nginx
sleep 2
name=$(basename "$RENEWED_LINEAGE")
disk=$(openssl x509 -in "$RENEWED_LINEAGE/cert.pem" -noout -fingerprint -sha256)
live=$(openssl s_client -connect localhost:443 -servername "$name" </dev/null 2>/dev/null |
       openssl x509 -noout -fingerprint -sha256)
if [ "$disk" != "$live" ]; then
  logger -p daemon.err "certificate for $name renewed but not served"
  exit 1
fi
