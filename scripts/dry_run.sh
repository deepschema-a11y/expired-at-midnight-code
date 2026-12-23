# dry_run.sh
# Rehearses renewal of every Certbot certificate against staging.
certbot renew --dry-run --quiet || { echo "dry run failed on $(hostname)"; exit 1; }
