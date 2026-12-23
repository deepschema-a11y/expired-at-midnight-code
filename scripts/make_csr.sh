# make_csr.sh
# Creates an EC key and a CSR with subject alternative names.
set -euo pipefail
CN="${1:?usage: make_csr.sh <name> [extra names...]}"
SAN="DNS:$CN"
for n in "${@:2}"; do SAN="$SAN,DNS:$n"; done
umask 077
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
  -keyout "$CN.key" -out "$CN.csr" -subj "/CN=$CN" \
  -addext "subjectAltName=$SAN"
openssl req -in "$CN.csr" -noout -verify -subject
