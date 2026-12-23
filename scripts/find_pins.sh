# find_pins.sh
# Looks for common signs of certificate pinning in source and config.
grep -rniE 'pin-sha256|certificatepinner|pinned(cert|certificate|publickey)|ssl[_-]?pinning' \
  "${1:-.}" 2>/dev/null || true
