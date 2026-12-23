# push_to_acm.sh
# Certbot deploy hook: re-imports a renewed certificate into an existing ACM ARN.
set -euo pipefail
: "${ACM_ARN:?set ACM_ARN}" "${RENEWED_LINEAGE:?run as a certbot deploy hook}"
aws acm import-certificate --certificate-arn "$ACM_ARN" \
  --certificate "fileb://$RENEWED_LINEAGE/cert.pem" \
  --private-key "fileb://$RENEWED_LINEAGE/privkey.pem" \
  --certificate-chain "fileb://$RENEWED_LINEAGE/chain.pem"
