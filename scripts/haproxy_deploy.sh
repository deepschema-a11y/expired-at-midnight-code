# haproxy_deploy.sh
# Certbot deploy hook: builds the combined PEM and reloads HAProxy safely.
set -euo pipefail
: "${RENEWED_LINEAGE:?run as a certbot deploy hook}"
name=$(basename "$RENEWED_LINEAGE")
target="/etc/haproxy/certs/$name.pem"
umask 077
cat "$RENEWED_LINEAGE/fullchain.pem" "$RENEWED_LINEAGE/privkey.pem" > "$target.new"
cp -p "$target" "$target.previous" 2>/dev/null || true
mv "$target.new" "$target"
if haproxy -c -f /etc/haproxy/haproxy.cfg >/dev/null; then
  systemctl reload haproxy
else
  [ -f "$target.previous" ] && mv "$target.previous" "$target"
  exit 1
fi
