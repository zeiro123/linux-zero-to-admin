# Module 11 cheat sheet

One page for revision. Every command here is taught in module 11.

## Skeleton

```bash
#!/bin/bash
set -euo pipefail

main() {
  local arg=${1:?usage: $0 ARG}
  printf '%s\n' "$arg"
}
main "$@"
```

## Quoting and expansion

```bash
"$v"            '$v literal'        "${v:-default}"
"${v:?required}"                    ${#v}
$(cmd)          $(( 3 * 7 ))        (( i++ ))
```

## Arguments

```bash
"$#"  "$@"  "$*"  "$0"  "$1"  shift 2
while getopts ":vn:h" o; do case $o in
  v) v=1;; n) n=$OPTARG;; h) usage; exit 0;;
  :) exit 2;; *) exit 2;; esac; done
shift $((OPTIND-1))
```

## Tests

```bash
[ -f "$f" ]   [ -d "$d" ]   [ -r "$f" ]   [ -s "$f" ]
[ "$a" = "$b" ]   [ "$n" -gt 5 ]
[[ $s == glob* ]]   [[ $s =~ ^[0-9]+$ ]]
case $x in a|b) ;; *) ;; esac
```

## Loops

```bash
for f in /dir/*; do ...; done
while IFS= read -r line; do ...; done < file
find . -print0 | while IFS= read -r -d '' f; do ...; done
mapfile -t lines < file
```

## Functions and arrays

```bash
f() { local x=$1; echo "$x"; }
a=(one "two words"); echo "${#a[@]}"; printf '%s\n' "${a[@]}"
declare -A m=([k]=v); echo "${m[k]}"
```

## Robustness

```bash
set -euo pipefail            shopt -s inherit_errexit
t=$(mktemp); trap 'rm -f "$t"' EXIT
die() { printf '%s\n' "$*" >&2; exit 1; }
exec 9>/tmp/lock; flock -n 9 || exit 0
```

## Debug

```bash
bash -x script.sh            PS4="+${LINENO}: " bash -x script.sh
shellcheck -S warning *.sh   shellcheck -f gcc script.sh
```

## Scheduling

```bash
crontab -e                   # 5 4 * * * /usr/local/bin/job.sh >> /var/log/job.log 2>&1
env -i PATH=/usr/bin:/bin /usr/local/bin/job.sh   # test as cron would
systemctl list-timers        # timers
systemd-analyze calendar '*:0/15'
```

## Python

```bash
python3 -m venv venv && . venv/bin/activate
python3 -c 'import pathlib, subprocess, argparse, json'
raise SystemExit(main())
```
