# to_pkcs12.sh
# Builds a PKCS12 keystore from a renewed certificate and key.
set -euo pipefail
DIR="${1:?certificate directory}"
OUT="${2:?output .p12 path}"
: "${STORE_PASS:?set STORE_PASS in the environment}"
umask 077
openssl pkcs12 -export -name app -in "$DIR/fullchain.pem" -inkey "$DIR/privkey.pem" \
  -out "$OUT.tmp" -passout env:STORE_PASS
mv "$OUT.tmp" "$OUT"
