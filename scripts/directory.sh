# directory.sh
# Shows the operations an ACME server advertises.
curl -s "${1:-https://acme-staging-v02.api.letsencrypt.org/directory}" | python3 -m json.tool
