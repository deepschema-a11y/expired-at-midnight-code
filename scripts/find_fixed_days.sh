# find_fixed_days.sh
# Lists lines that compare certificate age against a hard-coded number of days.
grep -rnE '(renew|expir|valid)[^=]{0,30}(=|-lt|-le|<)[[:space:]]*(30|60|80|83|90)\b' \
  "${1:-.}" --include='*.sh' --include='*.py' --include='*.conf' \
  --include='*.yaml' --include='*.yml' --include='*.ini' 2>/dev/null || true
