# rolling_restart.sh
# Restarts a service on each host in turn and waits for it to serve again.
set -euo pipefail
SERVICE="${1:?service}"; PORT="${2:?port}"; shift 2
for host in "$@"; do
  ssh "$host" "sudo systemctl restart '$SERVICE'"
  for i in $(seq 1 60); do
    timeout 3 openssl s_client -connect "$host:$PORT" </dev/null >/dev/null 2>&1 && break
    [ "$i" -eq 60 ] && { echo "$host did not come back" >&2; exit 1; }
    sleep 5
  done
  echo "$host restarted"
done
