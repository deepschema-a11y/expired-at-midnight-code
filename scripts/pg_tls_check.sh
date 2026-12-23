# pg_tls_check.sh
# Shows the certificate a PostgreSQL server presents, using STARTTLS support in openssl.
HOST="${1:?usage: pg_tls_check.sh <host> [port]}"; PORT="${2:-5432}"
openssl s_client -connect "$HOST:$PORT" -starttls postgres </dev/null 2>/dev/null |
  openssl x509 -noout -subject -enddate
