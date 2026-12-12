#!/usr/bin/env bash
# Verify repository layout and file naming conventions.
# Exits non-zero on any violation. Run from the repository root.
set -euo pipefail
fail=0
err() { printf 'FAIL %s\n' "$1" >&2; fail=1; }

for f in README.md CURRICULUM.md PROGRESS.md CONTRIBUTING.md ATTRIBUTIONS.md LICENSE LICENSE-CODE; do
  [ -f "$f" ] || err "missing root file: $f"
done

# Module directories: two digits, hyphen, lowercase slug.
while IFS= read -r d; do
  base=$(basename "$d")
  case "$base" in
    [0-9][0-9]-[a-z0-9]*) : ;;
    *) err "bad module directory name: $base" ;;
  esac
  case "$base" in
    *[A-Z]*|*_*|*" "*) err "module name must be lowercase hyphenated: $base" ;;
  esac
done < <(find . -maxdepth 1 -type d -name '[0-9][0-9]-*' | sort)

# Lesson and lab file names.
while IFS= read -r f; do
  base=$(basename "$f")
  case "$base" in
    [0-9][0-9]-*.md) : ;;
    README.md|exercises.md|solutions.md|quiz.md|cheatsheet.md) : ;;
    *) err "unexpected file name in module: $f" ;;
  esac
done < <(find . -path './.git' -prune -o -maxdepth 2 -name '*.md' -path './[0-9][0-9]-*' -print | sort)

while IFS= read -r f; do
  base=$(basename "$f")
  case "$base" in
    lab-[0-9][0-9]-*.md) : ;;
    *) err "bad lab file name: $f" ;;
  esac
done < <(find . -path './.git' -prune -o -path '*/labs/*.md' -print | sort)

# Every ticked path in PROGRESS.md must exist.
# The backticks are literal delimiters in PROGRESS.md, not command substitution.
# shellcheck disable=SC2016
while IFS= read -r p; do
  [ -z "$p" ] && continue
  [ -e "$p" ] || err "PROGRESS.md ticks a file that does not exist: $p"
done < <(sed -n 's/^- \[x\] `\([^`]*\)`.*/\1/p' PROGRESS.md)

# Every module README links must resolve inside the repository.
if command -v python3 >/dev/null 2>&1; then
  python3 scripts/check-internal-links.py || fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "structure check failed" >&2
  exit 1
fi
echo "structure check passed"
