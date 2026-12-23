# find_certs.sh
# Lists likely certificate and key files. Run with permission on your own hosts.
set -euo pipefail
find /etc /opt /srv -xdev -type f \
  \( -name '*.pem' -o -name '*.crt' -o -name '*.cer' -o -name '*.key' \
     -o -name '*.pfx' -o -name '*.p12' -o -name '*.jks' \) 2>/dev/null |
  grep -v -e '/etc/ssl/certs/' -e '/usr/share/ca-certificates' | sort
