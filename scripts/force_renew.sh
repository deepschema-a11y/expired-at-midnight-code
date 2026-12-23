# force_renew.sh
# Forces renewal of named Certbot lineages, one at a time, stopping on failure.
set -euo pipefail
for name in "$@"; do
  certbot renew --cert-name "$name" --force-renewal
  sleep 30
done
