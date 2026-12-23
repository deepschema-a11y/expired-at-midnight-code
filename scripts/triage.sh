# triage.sh
# One view of what a host is serving: dates, names, chain and verify result.
set -u
HOST="${1:?usage: triage.sh <host> [port]}"; PORT="${2:-443}"
OUT=$(openssl s_client -connect "$HOST:$PORT" -servername "$HOST" \
      -verify_hostname "$HOST" -showcerts </dev/null 2>&1)
echo "$OUT" | grep -E '^ *(s:|i:)|Verify return code'
echo "$OUT" | openssl x509 -noout -startdate -enddate -ext subjectAltName
