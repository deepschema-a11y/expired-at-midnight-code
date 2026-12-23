# mldsa_lab.sh
# Creates a throwaway ML-DSA root for testing. Needs OpenSSL 3.5 or later.
set -euo pipefail
openssl genpkey -algorithm ML-DSA-65 -out mldsa-root.key
openssl req -x509 -new -key mldsa-root.key -days 30 \
  -subj "/CN=ML-DSA Lab Root" -out mldsa-root.pem
openssl x509 -in mldsa-root.pem -noout -text | head -20
wc -c mldsa-root.pem
