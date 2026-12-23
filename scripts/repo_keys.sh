# repo_keys.sh
# Fails if a private key block is present in tracked files of a git repository.
if git grep -l -e '-----BEGIN [A-Z ]*PRIVATE KEY-----' -- . ':!*.md' ':!repo_keys.sh'; then
  echo "private key material found" >&2
  exit 1
fi
echo "no private keys in tracked files"
