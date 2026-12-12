#!/usr/bin/env bash
# Run every local check in one go. CI runs the same checks separately.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
status=0
for s in check-structure.sh check-lessons.sh check-no-emoji.sh check-secrets.sh check-placeholders.sh check-links.sh check-mermaid.sh check-progress.sh; do
  printf '\n== %s ==\n' "$s"
  if ! bash "scripts/$s"; then
    status=1
  fi
done
if command -v shellcheck >/dev/null 2>&1; then
  printf '\n== shellcheck ==\n'
  if ! find scripts -name '*.sh' -print0 | xargs -0 -r shellcheck; then
    status=1
  fi
fi
if command -v markdownlint-cli2 >/dev/null 2>&1; then
  printf '\n== markdownlint ==\n'
  markdownlint-cli2 '**/*.md' || status=1
fi
exit "$status"
