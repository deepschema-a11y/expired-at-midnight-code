# cm_status.sh
# Lists cert-manager certificates that are not Ready.
kubectl get certificates -A -o json |
  jq -r '.items[]
    | select([.status.conditions[]? | select(.type=="Ready" and .status=="True")] | length == 0)
    | "\(.metadata.namespace)/\(.metadata.name)  notAfter=\(.status.notAfter // "none")"'
