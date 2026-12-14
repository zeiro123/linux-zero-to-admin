---
title: Arguments and exit codes
module: 11
lesson: 03
difficulty: intermediate
time: 25 minutes
prerequisites: [11-02]
---

# Arguments and exit codes

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.02 |

## What you will be able to do

- Read positional parameters and shift through them.
- Explain the difference between `$@` and `$*` and when it bites.
- Parse options with `getopts`, including errors.
- Use exit codes to make a script usable by other automation.

## Why it matters

A script is a program. Its interface is its arguments and its exit code: that is what cron, systemd and other scripts use to decide what happened. A script that always exits 0 is a script nobody can monitor.

## In plain language

`$1` is the first argument, `$#` is how many, `$@` is all of them as separate words. `getopts` reads `-v` and `-o value` style options. The exit code is the script's answer to "did this work".

## Technically

| Variable | Meaning |
|---|---|
| `$0` | Script name |
| `$1..$9`, `${10}` | Positional parameters |
| `$#` | Count |
| `$@` | All parameters as separate words |
| `$*` | All parameters as one word when quoted |
| `$?` | Exit status of the last command |
| `OPTARG`, `OPTIND` | `getopts` value and index |

Exit codes: 0 success, 1 general failure, 2 misuse, 126 not executable, 127 not found, 128+n killed by signal n.

## Diagram

```mermaid
flowchart LR
    A["script -v -o out a b"] --> G[getopts consumes -v -o]
    G --> S["shift OPTIND-1"]
    S --> P["$@ = a b"]
```

Options first, then positional arguments.

## Commands

### `$@` versus `$*`

```bash
set -- "a b" "c"
printf 'star : %s\n' "$*"
printf 'at   : %s\n' "$@"
```

```text
star : a b c
at   : a b
at   : c
```

Line by line: `"$*"` joined the parameters with the first character of `IFS` into one string, so `printf` ran once. `"$@"` expanded to two separate arguments, so `printf` ran twice. Always use `"$@"` to forward arguments.

### Real exit codes

```bash
true; echo "true=$?"
false; echo "false=$?"
ls /nonexistent >/dev/null 2>&1; echo "ls-missing=$?"
asdf_nonexistent_cmd >/dev/null 2>&1; echo "command-not-found=$?"
(exit 42); echo "explicit=$?"
```

```text
true=0
false=1
ls-missing=2
command-not-found=127
explicit=42
```

Line by line: 2 is the standard "misuse or missing file" code from `ls`; 127 means the command was not found, which is something a monitoring check should distinguish from a failure.

### getopts, including the error paths

```bash
while getopts ":vo:h" opt; do
  case $opt in
    v) verbose=$((verbose+1));;
    o) out=$OPTARG;;
    h) echo "usage: $0 [-v] [-o file]"; exit 0;;
    :) echo "missing value for -$OPTARG" >&2; exit 2;;
    *) echo "unknown option -$OPTARG" >&2; exit 2;;
  esac
done
shift $((OPTIND-1))
```

```text
verbose=1 out=report.txt rest=extra1 extra2
missing value for -o
unknown option -z
```

Line by line: the leading `:` in `":vo:h"` makes `getopts` report errors in `opt` instead of printing them, which is what the `:` and `*` branches handle. `shift $((OPTIND-1))` leaves `$@` holding only the non-option arguments.

## Files and configuration

| Item | Purpose |
|---|---|
| `getopts` | POSIX option parsing |
| `getopt` | GNU long options, different tool |
| `shift N` | Drop N parameters |
| `exit N` | Set the script's status |
| `set --` | Replace the parameter list |

## Guided walkthrough

1. Print the interface.

   ```bash
   bash -c 'printf "count=%s args=%s\n" "$#" "$*"' _ one two
   ```

2. Require at least one argument.

   ```bash
   bash -c '[ "$#" -ge 1 ] || { echo "usage: $0 ARG" >&2; exit 2; }; echo "ok $1"' _ x
   ```

3. Parse with defaults and verify the rest.

   ```bash
   bash -c 'while getopts ":n:" o; do case $o in n) n=$OPTARG;; esac; done; shift $((OPTIND-1)); echo "n=${n:-1} rest=$*"' _ -n 5 a b
   ```

4. Propagate the code.

   ```bash
   bash -c 'grep -q root /etc/passwd; exit $?'; echo "grep-status=$?"
   ```

## Common mistakes

### `for a in $@` without quotes

Cause: it iterates most of the time.

Fix: `for a in "$@"`; unquoted `$@` splits arguments containing spaces.

### Script exits 0 after failures

Cause: the last command happened to succeed.

Fix: `exit` explicitly, or use `set -e` plus a trap for cleanup (lesson 11.09).

### `$?` read after another command

Cause: it looks adjacent.

Fix: capture immediately: `cmd; rc=$?`.

### Option parsing after positional arguments

Cause: it works for the tested case.

Fix: `getopts` stops at the first non-option; document that options come first, or use GNU `getopt`.

## Security notes

- Arguments are untrusted input: quote them, validate them, and never `eval` them.
- A script that accepts a path argument should reject absolute paths or `..` when it is meant to stay in a tree.
- Exit codes leak information (for example, whether a file exists); do not expose them to untrusted callers without thought.
- `$0` is attacker-controlled in some invocation paths; do not use it for authorisation decisions.

## Who uses this

- System administrators: tools that other scripts call.
- DevOps engineers: pipeline steps that must fail loudly.
- Network engineers: wrapper scripts around vendor tools.
- Security practitioners: input validation.
- Support staff: understanding why automation stops.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `getopts` | shell builtin | shell builtin |
| `getopt` | util-linux | util-linux |
| Exit code conventions | same | same |

## Exercises

**Beginner.** Print `$#` and each argument on its own line, safely.

**Intermediate.** Write a script with `-n` (number) and `-v` (verbose) options plus two positional arguments, and prove the parse.

**Challenge.** Design the interface for a backup tool: required arguments, optional flags, a `--dry-run`, and an exit code scheme a monitoring system can act on.

## Knowledge check

1. What is the difference between `"$@"` and `"$*"`?
2. What does `shift $((OPTIND-1))` do?
3. What does exit code 127 mean?
4. What does exit code 2 conventionally mean?
5. Why should a script exit non-zero on failure?

## Summary and further reading

Arguments are the interface and exit codes are the report. Quote `"$@"`, parse with `getopts`, and return codes that mean something.

- `man 1 bash` sections on PARAMETERS and SHELL BUILTIN COMMANDS
- `man 3 getopt`

## Navigation

Previous: [Variables and quoting](02-variables-and-quoting.md)
Next: [Conditionals and tests](04-conditionals-and-tests.md)
Module: [Module 11 overview](README.md)
