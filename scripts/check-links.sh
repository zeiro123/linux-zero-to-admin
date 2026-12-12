#!/usr/bin/env bash
# Internal links always; external links when lychee is available.
set -euo pipefail
python3 scripts/check-internal-links.py
if command -v lychee >/dev/null 2>&1; then
  lychee --config .lychee.toml --no-progress './**/*.md'
else
  echo "lychee not installed: external links not checked"
fi
