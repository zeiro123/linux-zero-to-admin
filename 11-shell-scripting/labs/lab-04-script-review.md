# Lab 04: Review a broken script and fix it

| | |
|---|---|
| Module | 11 |
| Time | 35 minutes |
| Environment | Any Linux host |

## Goal

Find eight deliberate bugs in a script, fix them, and prove each fix.

## Setup

```bash
cat > broken.sh <<'SCRIPT'
#!/bin/bash
# deletes files older than N days from a directory
dir=$1
days=$2
for f in $(ls $dir); do
  if [ $(find $dir/$f -mtime +$days) ]; then
    rm -rf $dir/$f
    echo deleted $f
  fi
done
exit 0
SCRIPT
chmod +x broken.sh
```

## Tasks

For each bug, state what it does, why it is wrong, and the minimal fix.

1. No arguments validation.
2. `for f in $(ls $dir)`.
3. Unquoted `$dir` in `ls`.
4. `find ... -mtime +$days` used as a condition.
5. `rm -rf` with an unquoted path.
6. `rm -rf` on a path that could be the directory itself.
7. Always exits 0.
8. No `set -euo pipefail`, no `--` before paths.

## Hints

<details>
<summary>Hint 1</summary>

Run ShellCheck first; it finds four immediately.

</details>

<details>
<summary>Hint 2</summary>

`find` used as a condition always succeeds, because a command that produces no output still exits 0.

</details>

<details>
<summary>Hint 3</summary>

Test with a directory whose name contains a space, and with an empty `$dir`.

</details>

## Verification

```bash
shellcheck -S info fixed.sh && echo "lint clean"
./fixed.sh; echo "exit=$?"
./fixed.sh /nonexistent 7; echo "exit=$?"
mkdir -p '/tmp/sp ace'; touch -d '40 days ago' '/tmp/sp ace/old.txt'; ./fixed.sh '/tmp/sp ace' 30
```

Expected: lint clean, exit 2 for missing or invalid arguments, and exactly one deletion reported for a path with a space in it.

## Solution

```bash
#!/bin/bash
set -euo pipefail

main() {
  local dir=${1:?usage: $0 DIR DAYS}
  local days=${2:?usage: $0 DIR DAYS}
  [ -d "$dir" ] || { printf 'not a directory: %s\n' "$dir" >&2; exit 2; }
  [[ $days =~ ^[0-9]+$ ]] || { printf 'DAYS must be a number\n' >&2; exit 2; }
  local f
  while IFS= read -r -d '' f; do
    printf 'deleted %s\n' "$f"
    rm -f -- "$f"
  done < <(find "$dir" -maxdepth 1 -type f -mtime +"$days" -print0)
}

main "$@"
```

The fixes: argument validation with `:?`, `find -print0` with `read -d ''` instead of `$(ls)`, quoting everywhere, `find` doing the selection instead of `rm` deciding, `-maxdepth 1 -type f` so directories are never removed, `-f` instead of `-rf`, `--` before paths, and a real exit code.

## Cleanup

```bash
rm -rf broken.sh fixed.sh '/tmp/sp ace'
```
