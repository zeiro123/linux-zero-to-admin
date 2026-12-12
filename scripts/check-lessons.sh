#!/usr/bin/env bash
# Every lesson must contain the seventeen required sections, in order.
set -euo pipefail
fail=0

required=(
  "## What you will be able to do"
  "## Why it matters"
  "## In plain language"
  "## Technically"
  "## Diagram"
  "## Commands"
  "## Files and configuration"
  "## Guided walkthrough"
  "## Common mistakes"
  "## Security notes"
  "## Who uses this"
  "## Debian and RHEL differences"
  "## Exercises"
  "## Knowledge check"
  "## Summary and further reading"
  "## Navigation"
)

count=0
while IFS= read -r f; do
  count=$((count + 1))
  last=0
  for heading in "${required[@]}"; do
    line=$(grep -n -F -m1 "$heading" "$f" | cut -d: -f1 || true)
    if [ -z "$line" ]; then
      echo "FAIL $f: missing section: $heading" >&2
      fail=1
    elif [ "$line" -lt "$last" ]; then
      echo "FAIL $f: section out of order: $heading" >&2
      fail=1
    else
      last=$line
    fi
  done
  # Front matter block required by the template.
  if [ "$(head -n 1 "$f")" != "---" ]; then
    echo "FAIL $f: no front matter" >&2
    fail=1
  fi
done < <(find . -path './.git' -prune -o -path './templates' -prune -o -regextype posix-extended \
         -regex '.*/[0-9][0-9]-[a-z0-9-]+\.md' -print | sort)

echo "checked $count lesson file(s)"
[ "$fail" -eq 0 ] && echo "lesson check passed"
exit "$fail"
