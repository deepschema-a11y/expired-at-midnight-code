# hook_review.sh
# Flags renewal hooks that are writable by group or others, or not owned by root.
set -euo pipefail
dir="${1:-/etc/letsencrypt/renewal-hooks}"
find "$dir" -type f \( -perm -0020 -o -perm -0002 -o ! -user root \) -printf '%M %u %p\n'
