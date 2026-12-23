# ssh_cert_info.sh
# Shows the validity of SSH certificates found beside public keys.
for f in "${1:-$HOME/.ssh}"/*-cert.pub; do
  [ -e "$f" ] || continue
  echo "== $f"
  ssh-keygen -L -f "$f" | grep -E 'Valid|Principals' 
done
