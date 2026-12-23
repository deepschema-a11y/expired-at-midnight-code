# k8s_certs.sh
# Prints namespace, secret name and expiry for every TLS secret.
set -euo pipefail
kubectl get secrets -A --field-selector type=kubernetes.io/tls \
  -o jsonpath='{range .items[*]}{.metadata.namespace} {.metadata.name} {.data.tls\.crt}{"\n"}{end}' |
while read -r ns name crt; do
  end=$(printf '%s' "$crt" | base64 -d | openssl x509 -noout -enddate | cut -d= -f2)
  echo "$ns/$name  $end"
done
