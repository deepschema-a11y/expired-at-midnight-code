# acm_renewal_check.sh
# Lists ACM certificates whose managed renewal is not succeeding.
set -euo pipefail
for arn in $(aws acm list-certificates --query 'CertificateSummaryList[].CertificateArn' --output text); do
  aws acm describe-certificate --certificate-arn "$arn" --output text \
    --query "Certificate.[DomainName,Type,RenewalSummary.RenewalStatus,NotAfter]" |
    awk '$3 != "SUCCESS"'
done
