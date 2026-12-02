<!--
source_module: "/$bunfs/root/chunk-c230ppwy.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "mr"
  - var_1: "e"
-->
# non-github.com origin as a GHE signal. An EXPLICIT github.com host
# above skips the origin probe: it must not be kicked off the relay
# by the checkout heuristic.
rhost=''
if [ -n "$repo" ]; then
  case "$repo" in
    *://*) rhost="${repo#*://}"; rhost="${rhost%%/*}"; rhost="${rhost##*@}"; rhost="${rhost%%:*}" ;;
    */*/*) rhost="${repo%%/*}" ;;
  esac
elif [ -z "$host" ]; then
  origin="$(git config --get remote.origin.url 2>/dev/null || true)"
  case "$origin" in
    *://*) rhost="${origin#*://}"; rhost="${rhost%%/*}"; rhost="${rhost##*@}"; rhost="${rhost%%:*}" ;;
    *@*:*) rhost="${origin#*@}"; rhost="${rhost%%:*}" ;;
  esac
fi
rhost="$(printf %s "$rhost" | tr '[:upper:]' '[:lower:]')"
if [ -n "$rhost" ] && [ "$rhost" != '${var_0}' ]; then
  exec '${var_1}' "$@"
fi
