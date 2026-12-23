# prove_renewal.sh
# Forces one renewal and confirms that the served certificate actually changed.
set -euo pipefail
NAME="${1:?certificate name}"
fp() {
  openssl s_client -connect "$NAME:443" -servername "$NAME" </dev/null 2>/dev/null |
    openssl x509 -noout -fingerprint -sha256
}
before=$(fp)
certbot renew --cert-name "$NAME" --force-renewal
sleep 5
after=$(fp)
if [ "$before" = "$after" ]; then
  echo "served certificate did not change" >&2
  exit 1
fi
echo "renewal verified for $NAME"
