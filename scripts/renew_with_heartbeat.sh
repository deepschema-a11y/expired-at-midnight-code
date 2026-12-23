# renew_with_heartbeat.sh
# Runs the renewal check and records the outcome for monitoring to collect.
status=ok
certbot renew --quiet || status=failed
printf '%s %s %s\n' "$(date -u +%FT%TZ)" "$(hostname)" "$status" \
  >> /var/log/acme-heartbeat.log
[ "$status" = ok ]
