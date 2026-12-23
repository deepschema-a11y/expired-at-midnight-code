# challenge_path_test.sh
# Proves the challenge directory is served from outside.
set -euo pipefail
HOST="${1:?host}"; ROOT="${2:-/var/www/acme}"
mkdir -p "$ROOT/.well-known/acme-challenge"
echo ok > "$ROOT/.well-known/acme-challenge/selftest"
curl -fsS "http://$HOST/.well-known/acme-challenge/selftest"
rm "$ROOT/.well-known/acme-challenge/selftest"
