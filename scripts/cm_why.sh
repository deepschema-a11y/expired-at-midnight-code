# cm_why.sh
# Walks the cert-manager objects behind one certificate.
set -u
NS="${1:?namespace}"; NAME="${2:?certificate name}"
kubectl describe certificate "$NAME" -n "$NS" | sed -n '/Status:/,$p'
kubectl get certificaterequest,order,challenge -n "$NS"
for c in $(kubectl get challenge -n "$NS" -o name); do
  kubectl get "$c" -n "$NS" -o jsonpath='{.spec.dnsName}{": "}{.status.reason}{"\n"}'
done
