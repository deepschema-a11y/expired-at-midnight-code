# mesh_root_expiry.sh
# Prints the expiry of a mesh CA certificate stored in a Kubernetes secret.
# Usage: mesh_root_expiry.sh <namespace> <secret> <key>
set -euo pipefail
kubectl get secret "$2" -n "$1" -o "jsonpath={.data.$3}" |
  base64 -d | openssl x509 -noout -subject -enddate
