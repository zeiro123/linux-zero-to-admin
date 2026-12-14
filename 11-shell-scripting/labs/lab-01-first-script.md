# Lab 01: Write, harden and lint a first script

| | |
|---|---|
| Module | 11 |
| Time | 30 minutes |
| Environment | Any Linux host with `shellcheck` |

## Goal

Take a three-line script to something another administrator could run safely.

## Tasks

1. Write a script that reports hostname, kernel, uptime and root filesystem use.
2. Add `set -euo pipefail` and a `main` function.
3. Require one optional argument (a path, default `/`) and reject a path that does not exist with exit 2.
4. Run ShellCheck at warning severity and fix everything it reports.
5. Prove it behaves when the path is missing, when a variable is unset, and when run from cron's minimal environment.

## Hints

<details>
<summary>Hint 1</summary>

`${1:-/}` gives a default; `[ -e "$p" ] || exit 2` rejects a bad path.

</details>

<details>
<summary>Hint 2</summary>

`env -i PATH=/usr/bin:/bin ./script.sh` approximates cron.

</details>

<details>
<summary>Hint 3</summary>

`shellcheck -S warning` filters notes; fix those too before you finish.

</details>

## Verification

```bash
./report.sh; echo "exit=$?"
./report.sh /nonexistent; echo "exit=$?"
env -i PATH=/usr/bin:/bin ./report.sh; echo "exit=$?"
shellcheck -S warning report.sh && echo "lint clean"
```

Expected: exit 0 for a valid path, exit 2 for a missing one, 0 under the minimal environment, and no ShellCheck output.

## Solution

```bash
#!/bin/bash
set -euo pipefail

report() {
  local path=$1
  printf 'host: %s\n' "$(hostname)"
  printf 'kernel: %s\n' "$(uname -r)"
  printf 'uptime: %s
' "$(cut -d' ' -f1 /proc/uptime)"
  printf 'use: %s\n' "$(df -h --output=pcent "$path" | tail -1 | tr -d ' ')"
}

main() {
  local path=${1:-/}
  [ -e "$path" ] || { printf 'no such path: %s\n' "$path" >&2; exit 2; }
  report "$path"
}

main "$@"
```

## Cleanup

```bash
rm -f report.sh
```
