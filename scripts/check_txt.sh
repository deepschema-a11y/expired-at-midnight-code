# check_txt.sh
# Shows the challenge record as each authoritative server returns it.
set -euo pipefail
NAME="${1:?usage: check_txt.sh <domain>}"
ZONE="${2:-$NAME}"
for ns in $(dig +short NS "$ZONE"); do
  echo "== $ns"
  dig +short TXT "_acme-challenge.$NAME" @"$ns"
done
