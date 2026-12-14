---
title: Conditionals and tests
module: 11
lesson: 04
difficulty: beginner
time: 25 minutes
prerequisites: [11-03]
---

# Conditionals and tests

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.03 |

## What you will be able to do

- Choose between `[ ]`, `[[ ]]` and `case` with a reason.
- Use string, numeric and file tests without quoting bugs.
- Explain what `[[ ]]` adds that `[ ]` cannot do.
- Write a `case` statement that reads like a lookup table.

## Why it matters

Tests are where shell scripts get subtle: `[ $1 = x ]` breaks when the argument contains spaces or is empty. The fix is quoting plus knowing which construct you are using.

## In plain language

`[ ]` is a command: it checks one thing and returns a status. `[[ ]]` is a shell keyword: it understands globs and regex and needs fewer quotes. `case` matches patterns and is the cleanest way to dispatch.

## Technically

| Test | Meaning |
|---|---|
| `-z` / `-n` | empty / non-empty string |
| `-eq -ne -lt -le -gt -ge` | numeric comparison |
| `-f` / `-d` / `-r` / `-w` / `-x` | file / directory / readable / writable / executable |
| `-s` | file exists and is non-empty |

`[[ ]]` differences: word splitting does not apply to the left-hand side, `==` does glob matching, `=~` does regex, and `&&` and `||` work inside.

## Diagram

```mermaid
flowchart LR
    T[test] --> S[string, numeric, file]
    K["[[ ]]"] --> G[glob and regex matching]
    C[case] --> M[pattern dispatch]
```

Three constructs, three jobs.

## Commands

### The tests that matter

```bash
s=""; [ -z "$s" ] && echo "empty string detected"
[ 5 -gt 3 ] && echo "numeric gt works"
[[ "abc" == a* ]] && echo "[[ ]] glob match"
[ "abc" == a* ] && echo "single-bracket glob matched" || echo "single-bracket does NOT glob"
f=/etc/hostname; [ -f "$f" ] && [ -r "$f" ] && echo "file exists and readable"
```

```text
empty string detected
numeric gt works
[[ ]] glob match
single-bracket does NOT glob
file exists and readable
```

Line by line: the fourth line is the teaching case. With `[ ]`, the right-hand side is a plain string, so matching a literal `a*` fails; `[[ ]]` treats it as a pattern. Both empty-string tests and numeric tests need the quoting discipline shown.

### case as a dispatch table

```bash
for x in start stop restart other; do
  case $x in
    start) echo "$x -> start";;
    stop) echo "$x -> stop";;
    restart|reload) echo "$x -> reload";;
    *) echo "$x -> unknown";;
  esac
done
```

```text
start -> start
stop -> stop
restart -> reload
other -> unknown
```

Line by line: `|` separates patterns in one branch; `)` ends the pattern list; `;;` ends the branch; `*)` is the default and must be last. No fall-through: exactly one branch runs.

## Files and configuration

| Construct | Use for |
|---|---|
| `[ ]` | POSIX scripts, one simple test |
| `[[ ]]` | Bash scripts, patterns and regex |
| `(( ))` | Arithmetic conditions |
| `case` | Multiple known values |
| `if cmd` | Testing a command's own success |

## Guided walkthrough

1. Test a file safely.

   ```bash
   f="$1"; [ -f "$f" ] || { echo "no file: $f" >&2; exit 2; }; wc -l < "$f"
   ```

2. Compare numbers.

   ```bash
   a=5; b=10; [ "$a" -lt "$b" ] && echo "a<b"; (( a < b )) && echo "same via (())"
   ```

3. Match a pattern.

   ```bash
   v=2026-12-14.log; [[ $v =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2} ]] && echo "dated name"
   ```

4. Dispatch on `$1`.

   ```bash
   case "${1:-}" in start|stop) echo "action $1";; *) echo "usage: $0 start|stop" >&2; exit 2;; esac
   ```

## Common mistakes

### Unquoted variables in `[ ]`

Cause: `[ $1 = x ]` with an empty `$1` becomes `[ = x ]`, a syntax error.

Fix: `[ "${1:-}" = x ]`, or use `[[ ]]`.

### `[` with `&&` inside

Cause: it reads like an if statement.

Fix: `[ ]` is a command; use `-a` (deprecated) or two commands with `&&`, or `[[ ]]`.

### `case` without a default

Cause: unhandled values silently do nothing.

Fix: always `*)` with an error and a non-zero exit.

### `[[ ]]` in a POSIX script

Cause: it is convenient.

Fix: `#!/bin/bash` must match the construct; `sh` (dash on Debian) rejects `[[ ]]`.

## Security notes

- `[ -e "$path" ]` follows symlinks; a TOCTOU race means the file can change between test and use. Open with O_EXCL or use `mktemp`.
- Regex matching with `=~` and unquoted patterns can be a re-injection vector; put the pattern in a variable.
- Never test then act on another user's files without accepting the race.

## Who uses this

- System administrators: every script.
- DevOps engineers: pipeline conditions.
- Network engineers: configuration templates.
- Security practitioners: race conditions in scripts.
- Support staff: reading other people's conditions.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `[[ ]]` | bash | bash |
| `[ ]` | coreutils or builtin | coreutils or builtin |
| `=~` | bash 3+ | bash 3+ |

## Exercises

**Beginner.** Write a test that reports whether a file is readable and non-empty.

**Intermediate.** Convert a four-branch `if/elif` into a `case` and compare readability.

**Challenge.** Explain, with examples, three things `[[ ]]` does that `[ ]` cannot, and one situation where `[ ]` is still the right choice.

## Knowledge check

1. Why does `[ "abc" == a* ]` not match?
2. Which tests check file type?
3. What ends a `case` branch?
4. When is `if cmd` better than `if [ ... ]`?
5. Why quote the left side of a test?

## Summary and further reading

Tests decide what a script does; quoting decides whether the test works at all. Use `[[ ]]` in bash for patterns, `case` for dispatch, and quote everywhere in `[ ]`.

- `man 1 bash` section on CONDITIONAL EXPRESSIONS
- `man 1 test`

## Navigation

Previous: [Arguments and exit codes](03-arguments-and-exit-codes.md)
Next: [Loops](05-loops.md)
Module: [Module 11 overview](README.md)
