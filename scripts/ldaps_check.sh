# ldaps_check.sh
# Shows expiry of the certificate on each named directory server.
for h in "$@"; do
  printf '%s: ' "$h"
  timeout 5 openssl s_client -connect "$h:636" -servername "$h" </dev/null 2>/dev/null |
    openssl x509 -noout -enddate || echo "no answer"
done
