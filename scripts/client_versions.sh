# client_versions.sh
# Reports which ACME clients are installed on this host and their versions.
for c in certbot lego caddy; do
  command -v "$c" >/dev/null && echo "$c: $("$c" --version 2>&1 | head -1)"
done
[ -x "$HOME/.acme.sh/acme.sh" ] && "$HOME/.acme.sh/acme.sh" --version | tail -1
exit 0
