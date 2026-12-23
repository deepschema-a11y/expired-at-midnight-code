# aws_certs.sh
# Lists ACM certificates in every region with their type and expiry.
set -euo pipefail
for region in $(aws ec2 describe-regions --query 'Regions[].RegionName' --output text); do
  aws acm list-certificates --region "$region" \
    --query "CertificateSummaryList[].[DomainName,Type,NotAfter,InUse]" \
    --output text | sed "s/^/$region\t/"
done
