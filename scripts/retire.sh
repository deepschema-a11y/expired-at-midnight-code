# retire.sh
# Deletes a Certbot lineage after showing what is still served for the name.
set -uo pipefail
NAME="${1:?usage: retire.sh <certificate-name>}"
if timeout 5 openssl s_client -connect "$NAME:443" -servername "$NAME" \
     </dev/null >/dev/null 2>&1; then
  echo "$NAME still answers on 443. Remove traffic first." >&2
  exit 1
fi
certbot delete --cert-name "$NAME"
