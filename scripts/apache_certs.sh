# apache_certs.sh
# Lists every certificate file named in Apache configuration, with its expiry.
grep -rhiE '^[[:space:]]*SSLCertificateFile' /etc/apache2 /etc/httpd 2>/dev/null |
  awk '{print $2}' | sort -u |
while read -r f; do
  printf '%s  %s\n' "$f" "$(openssl x509 -in "$f" -noout -enddate 2>&1)"
done
