#!/usr/bin/env bash
# Extract every Mermaid block and verify that it parses and renders.
# Extraction lives in scripts/extract-mermaid.py so it can be reused.
set -euo pipefail
cd "$(dirname "$0")/.." || exit 1
if ! command -v mmdc >/dev/null 2>&1; then
  echo "mmdc not installed: skipping render check (install @mermaid-js/mermaid-cli)"
  exit 0
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
count=$(python3 scripts/extract-mermaid.py "$tmp")
echo "extracted $count diagram(s)"
fail=0
for f in "$tmp"/*.mmd; do
  [ -e "$f" ] || continue
  if ! mmdc -i "$f" -o "$f.svg" >/dev/null 2>&1; then
    echo "FAIL mermaid render: $(basename "$f")" >&2
    fail=1
  fi
done
[ "$fail" -eq 0 ] && echo "mermaid check passed"
exit "$fail"
