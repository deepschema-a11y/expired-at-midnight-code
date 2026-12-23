# pq_probe.sh
# Asks a server to negotiate only the hybrid group. Needs OpenSSL 3.5 or later.
set -u
HOST="${1:?usage: pq_probe.sh <host> [port]}"; PORT="${2:-443}"
if openssl s_client -connect "$HOST:$PORT" -servername "$HOST" -tls1_3 \
     -groups X25519MLKEM768 </dev/null 2>/dev/null | grep -q '^New, TLSv1.3'; then
  echo "$HOST accepts X25519MLKEM768"
else
  echo "$HOST did not (or local OpenSSL lacks the group)"
fi
