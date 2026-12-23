# pg_deploy.sh
# Installs a renewed certificate for PostgreSQL and reloads it.
set -euo pipefail
SRC="${1:?certificate directory}"; PGDATA="${2:?data directory}"
install -o postgres -g postgres -m 0600 "$SRC/privkey.pem" "$PGDATA/server.key"
install -o postgres -g postgres -m 0644 "$SRC/fullchain.pem" "$PGDATA/server.crt"
su postgres -c "pg_ctl reload -D '$PGDATA'"
