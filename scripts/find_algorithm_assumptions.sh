# find_algorithm_assumptions.sh
# Lists code and config that names a specific key type or curve.
grep -rnE '(RSA|ECDSA|secp256r1|prime256v1|SHA256withRSA|SHA256withECDSA|key[_-]?size *[=:] *(2048|4096))' \
  "${1:-.}" --include='*.py' --include='*.java' --include='*.go' \
  --include='*.conf' --include='*.yaml' 2>/dev/null || true
