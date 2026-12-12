#!/usr/bin/env bash
# Report progress honestly: ticked files must exist and be non-trivial.
set -euo pipefail
fail=0
# The backticks are literal delimiters in PROGRESS.md, not command substitution.
# shellcheck disable=SC2016
while IFS= read -r p; do
  [ -z "$p" ] && continue
  if [ ! -e "$p" ]; then
    echo "FAIL ticked but missing: $p" >&2
    fail=1
  elif [ -f "$p" ] && [ "${p##*.}" = "md" ] && [ "$(wc -c <"$p")" -lt 200 ]; then
    echo "WARN ticked but very small: $p" >&2
  fi
done < <(sed -n 's/^- \[x\] `\([^`]*\)`.*/\1/p' PROGRESS.md)
total=$(grep -c '^- \[[ x]\] `' PROGRESS.md || true)
done_count=$(grep -c '^- \[x\]' PROGRESS.md || true)
echo "progress: ${done_count} of ${total} file items complete"
[ "$fail" -eq 0 ] && echo "progress check passed"
exit "$fail"
