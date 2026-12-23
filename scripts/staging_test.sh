# staging_test.sh
# Rehearses issuance against the Let's Encrypt staging service with Certbot.
set -euo pipefail
NAME="${1:?usage: staging_test.sh <name> <webroot>}"
ROOT="${2:?webroot path required}"
certbot certonly --staging --non-interactive --agree-tos \
  -m pki@northmill.example --webroot -w "$ROOT" -d "$NAME" \
  --config-dir ./acme-test/config --work-dir ./acme-test/work \
  --logs-dir ./acme-test/logs
