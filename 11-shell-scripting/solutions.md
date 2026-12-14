# Module 11 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `printf '%s args=%s\n' "$0" "$#"` inside a script with `#!/bin/bash`.

**2.** Unquoted expansion splits into two arguments; quoted stays one.

**3.** `[ -f "$p" ] && [ -r "$p" ]`.

**4.** `for f in /etc/*.conf; do printf '%s\n' "$f"; done`.

**5.** `read -r a; read -r b; echo $((a+b))`.

## Intermediate

**6.** A function using `printf '%s %s\n' "$(date -Iseconds)" "$*" >&2` and `return 1`.

**7.** `while getopts ":vn:" o; do case $o in v) ...;; n) n=$OPTARG;; :) exit 2;; *) exit 2;; esac; done`.

**8.** `printf 'a\nb\n' | while read -r l; do c=$((c+1)); done; echo "$c"` prints nothing; the fix is `< <(printf ...)` or `mapfile`.

**9.** `t=$(mktemp); trap 'rm -f "$t"' EXIT`, then `false`; the file is gone afterwards.

**10.** Quote expansions, replace `$(ls)` with a glob, check `cd`, and re-run `shellcheck`.

## Challenge

**11.** Take `flock -n` on a lock file, exit 0 when already running, exit 2 on misuse, exit 1 on failure; use `mktemp` and a trap for cleanup.

**12.** `find ... -print0 | while IFS= read -r -d '' f; do ...; done`, proven with names containing a space, a newline and a single quote.

**13.** 0 success, 1 backup failed, 2 misuse, 3 source missing, 4 destination full; monitoring can distinguish a configuration error from a storage failure.

**14.** Gains: journal logging, catch-up, no overlap, dependencies, resource limits. Loses: cron's ubiquity and the simplicity of one file.

## Quiz answers

1. The kernel runs the interpreter named after `#!` with the script path.
2. The execute bit decides whether the kernel is involved.
3. `bad interpreter`, because the path after `#!` does not exist.
4. Single quotes are literal; double quotes expand.
5. `export`.
6. `${V:-default}`.
7. `"$@"` expands to separate words; `"$*"` joins them.
8. 127 means command not found.
9. `[[ ]]` does glob and regex matching.
10. `case` dispatches on patterns and needs `;;` per branch.
11. `IFS=` and `-r` stop trimming and backslash interpretation.
12. NUL, which is why `find -print0` is safe.
13. `local`.
14. `return` carries 0-255; output goes on stdout.
15. `"${a[@]}"` expands to one word per element.
16. `declare -A`.
17. `-s` suppresses echo, `-t` sets a timeout.
18. `-e` does not fire in conditions, on the left of `&&`/`||`, or after `!`.
19. `pipefail` makes a pipeline fail if any part fails.
20. `mktemp` avoids predictable names that can be pre-created as symlinks.
