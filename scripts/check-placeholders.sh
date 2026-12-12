#!/usr/bin/env bash
# No unfinished-work markers may be committed.
set -euo pipefail
pattern='TODO|TBD|FIXME|XXX|lorem ipsum|coming soon|to be written|to be added'
if git grep --untracked -n -I -E "$pattern" -- '*.md' '*.sh' '*.yml' '*.yaml' 2>/dev/null | grep -v 'check-placeholders.sh'; then
  echo "placeholder check failed" >&2
  exit 1
fi
echo "placeholder check passed"
