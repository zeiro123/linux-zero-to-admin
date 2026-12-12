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

# CI runners and containers usually need the browser sandbox disabled.
args=()
if [ -f scripts/puppeteer.json ]; then
  args+=(-p scripts/puppeteer.json)
fi

fail=0
for f in "$tmp"/*.mmd; do
  [ -e "$f" ] || continue
  if ! mmdc "${args[@]}" -i "$f" -o "$f.svg" >"$tmp/err.txt" 2>&1; then
    echo "FAIL mermaid render: $(basename "$f")" >&2
    head -n 4 "$tmp/err.txt" >&2
    fail=1
  fi
done
[ "$fail" -eq 0 ] && echo "mermaid check passed"
exit "$fail"
