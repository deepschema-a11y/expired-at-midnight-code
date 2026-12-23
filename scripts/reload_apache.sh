# reload_apache.sh
# Certbot deploy hook for Apache.
set -euo pipefail
if command -v apache2ctl >/dev/null; then
  apache2ctl configtest && systemctl reload apache2
else
  apachectl configtest && systemctl reload httpd
fi
