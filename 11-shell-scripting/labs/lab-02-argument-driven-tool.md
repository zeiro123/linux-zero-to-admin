# Lab 02: Build an argument-driven tool

| | |
|---|---|
| Module | 11 |
| Time | 35 minutes |
| Environment | Any Linux host |

## Goal

Build a tool with options, positional arguments, validation and a documented exit-code scheme.

## Tasks

1. Accept `-n COUNT` (default 1), `-v` (verbose) and a required directory argument.
2. Reject an unknown option and a missing option value with exit 2.
3. Print the `COUNT` largest files in the directory, sorted, with sizes.
4. In verbose mode, also print the number of entries scanned.
5. Document the interface in an `-h` output.
6. Prove each error path returns the documented code.

## Hints

<details>
<summary>Hint 1</summary>

`getopts ":n:vh"` with `:` and `*` branches handles both error cases.

</details>

<details>
<summary>Hint 2</summary>

`shift $((OPTIND-1))` leaves the directory in `$1`.

</details>

<details>
<summary>Hint 3</summary>

`find "$dir" -maxdepth 1 -type f -printf '%s %p\n' | sort -rn | head -n "$n"`.

</details>

## Verification

```bash
./largest.sh -n 2 /etc; echo "exit=$?"
./largest.sh -n; echo "exit=$?"
./largest.sh -z /etc; echo "exit=$?"
./largest.sh; echo "exit=$?"
./largest.sh -h | head -3
```

Expected: exit 0 with two files, exit 2 for each misuse, and a usage block from `-h`.

## Solution

```bash
#!/bin/bash
set -euo pipefail

usage() { printf 'usage: %s [-v] [-n COUNT] DIR\n' "$0"; }

n=1; verbose=0
while getopts ":n:vh" opt; do
  case $opt in
    n) n=$OPTARG;;
    v) verbose=$((verbose+1));;
    h) usage; exit 0;;
    :) printf 'missing value for -%s\n' "$OPTARG" >&2; exit 2;;
    *) printf 'unknown option -%s\n' "$OPTARG" >&2; usage >&2; exit 2;;
  esac
done
shift $((OPTIND-1))

dir=${1:-}
[ -n "$dir" ] || { usage >&2; exit 2; }
[ -d "$dir" ] || { printf 'not a directory: %s\n' "$dir" >&2; exit 2; }
[[ $n =~ ^[0-9]+$ ]] || { printf 'COUNT must be a number\n' >&2; exit 2; }

find "$dir" -maxdepth 1 -type f -printf '%s %p\n' | sort -rn | head -n "$n"
[ "$verbose" -gt 0 ] && printf 'scanned %s entries\n' "$(find "$dir" -maxdepth 1 | wc -l)" >&2
exit 0
```

## Cleanup

```bash
rm -f largest.sh
```
