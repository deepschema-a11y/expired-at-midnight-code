# pq_ready.sh
# Reports whether the local OpenSSL knows the hybrid group.
openssl version
if openssl list -tls-groups 2>/dev/null | grep -qi 'X25519MLKEM768'; then
  echo "hybrid group available"
else
  echo "hybrid group not available in this OpenSSL"
fi
