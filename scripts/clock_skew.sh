# clock_skew.sh
# Compares the local clock with the Date header from a server you trust.
URL="${1:?usage: clock_skew.sh <https-url>}"
remote=$(curl -sI "$URL" | tr -d '\r' | awk -F': ' 'tolower($1)=="date"{print $2}')
[ -n "$remote" ] || { echo "no Date header" >&2; exit 1; }
echo "skew: $(( $(date -u +%s) - $(date -u -d "$remote" +%s) )) seconds"
