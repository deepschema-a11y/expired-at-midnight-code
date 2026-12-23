# both_families.sh
# Checks the HTTP challenge path over IPv4 and IPv6.
for v in 4 6; do
  printf 'IPv%s: ' "$v"
  curl -"$v" -s -o /dev/null -w '%{http_code}\n' --max-time 8 \
    "http://$1/.well-known/acme-challenge/probe" || echo "no connection"
done
