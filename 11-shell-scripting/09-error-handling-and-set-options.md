---
title: Error handling and set options
module: 11
lesson: 09
difficulty: intermediate
time: 30 minutes
prerequisites: [11-08]
---

# Error handling and set options

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 11.08 |

## What you will be able to do

- Use `set -euo pipefail` and explain exactly what each part does.
- Name the cases where `set -e` does not fire, which is where bugs hide.
- Clean up reliably with `trap ... EXIT` and `mktemp`.
- Design a script that fails loudly instead of half-working.

## Why it matters

A script that continues after a failed `cd` can delete the wrong tree. `set -e` prevents most of that, but it is not a switch that makes a script safe: it has documented exceptions, and knowing them is the difference between confidence and a false sense of safety.

## In plain language

`-e` stops on a failed command, `-u` stops on an unset variable, `-o pipefail` stops when any part of a pipeline fails. `trap` runs cleanup however the script ends.

## Technically

`set -e` does **not** trigger when the failing command is: part of a condition (`if`, `while`, `until`), the left side of `&&` or `||`, negated with `!`, or inside a subshell whose result is tested. It also does not cover failures inside command substitution unless `inherit_errexit` is set.

## Diagram

```mermaid
flowchart LR
    C[command fails] --> Q{in a condition or list?}
    Q -->|yes| X[set -e does not fire]
    Q -->|no| E[script exits]
```

The exceptions are where silent bugs live.

## Commands

### What -e does and does not do

```bash
bash -c 'set -e; echo before; false; echo after'; echo "exit=$?"
bash -c 'set -e; if false; then echo yes; fi; echo survived'; echo "exit=$?"
bash -c 'set -e; false || echo "handled"; echo survived'; echo "exit=$?"
```

```text
before
exit=1
survived
exit=0
handled
survived
exit=0
```

Line by line: the first stops before printing `after`. The second survives because the failure is the condition of an `if`. The third survives because the failure is on the left of `||`. Both survivors are intentional shell semantics, and both are places where a real error can be swallowed if you are careless.

### -u and pipefail

```bash
bash -c 'set -u; echo "$UNDEFINED_VAR"'
bash -c 'false | true; echo "no-pipefail=$?"'
bash -c 'set -o pipefail; false | true; echo "pipefail=$?"'
```

```text
bash: UNDEFINED_VAR: unbound variable
no-pipefail=0
pipefail=1
```

Line by line: without `pipefail`, a pipeline reports the status of its last command, so a failing producer is invisible. With it, any failure counts.

### Cleanup that always runs

```bash
bash -c 'tmp=$(mktemp); trap "rm -f $tmp; echo cleaned" EXIT; echo "work in $tmp"'
```

```text
work in /tmp/tmp.<random>
cleaned
```

Line by line: the temporary file is created with a safe name and removed on exit, whether the script succeeded or failed. Using `mktemp` rather than a fixed name also removes a symlink-attack window.

## Files and configuration

| Item | Purpose |
|---|---|
| `set -euo pipefail` | The usual baseline |
| `trap 'cleanup' EXIT` | Always run |
| `trap '...' INT TERM` | Signals |
| `mktemp -d` | Temporary directory |
| `shopt -s inherit_errexit` | Make `$( )` inherit `-e` |
| `set -E` | Inherit `ERR` trap in functions |

## Guided walkthrough

1. Write a script skeleton with all of it.

   ```bash
   cat > /tmp/skel.sh <<'EOF'
   #!/bin/bash
   set -euo pipefail
   workdir=$(mktemp -d)
   trap 'rm -rf "$workdir"' EXIT
   main() { echo "working in $workdir"; }
   main "$@"
   EOF
   bash /tmp/skel.sh
   ```

2. Show the subshell hole.

   ```bash
   bash -c 'set -e; x=$(false); echo "reached after substitution"'
   bash -c 'set -e; shopt -s inherit_errexit; x=$(false); echo "should not print"'
   ```

3. Fail with a message and a code.

   ```bash
   bash -c 'die() { printf "%s\n" "$*" >&2; exit 1; }; [ -f /nope ] || die "missing file"'
   ```

4. Confirm cleanup runs on failure.

   ```bash
   bash -c 'set -e; t=$(mktemp); trap "echo cleaned; rm -f $t" EXIT; false; echo unreachable'
   ```

## Common mistakes

### `set -e` and unchecked command substitution

Cause: it looks protected.

Fix: `x=$(cmd) || exit 1`, or `shopt -s inherit_errexit`.

### Cleanup skipped on failure

Cause: cleanup was at the end of the script.

Fix: `trap '...' EXIT`, which runs on every exit path.

### Fixed temporary file name

Cause: it is convenient.

Fix: `mktemp`; a predictable name in `/tmp` is a symlink attack target.

### `|| true` everywhere to silence errors

Cause: it makes the script pass.

Fix: handle the error explicitly or let it fail; `|| true` is how real failures disappear.

## Security notes

- `trap` code runs with the script's privileges; keep it short and quote paths inside it.
- Temporary files must be created with `mktemp`, not guessed, to avoid symlink attacks in shared directories.
- Failing closed is the correct default for security-relevant scripts: exit non-zero rather than continuing with partial state.
- Do not print secrets in error messages; `set -x` will print them too (lesson 11.10).

## Who uses this

- System administrators: scripts that touch production.
- DevOps engineers: deployment steps that must not half-run.
- Network engineers: batch configuration.
- Security practitioners: fail-closed design.
- Support staff: understanding why a script stopped.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `mktemp` | coreutils | coreutils |
| `inherit_errexit` | bash 4.4+ | bash 4.4+ |
| `set -o pipefail` | bash | bash |

## Exercises

**Beginner.** Show the difference in behaviour between a pipeline with and without `pipefail`.

**Intermediate.** Write a script with `mktemp` and a `trap` that cleans up, and prove cleanup happens when a command in the middle fails.

**Challenge.** Take a script without error handling and add `set -euo pipefail`, traps and explicit checks; list every place where the new version behaves differently and why.

## Knowledge check

1. What does `set -e` not cover?
2. What does `pipefail` change?
3. What does `set -u` catch?
4. Why `mktemp` rather than a fixed name?
5. When does an `EXIT` trap run?

## Summary and further reading

`set -euo pipefail` plus an `EXIT` trap is the baseline, not a guarantee. Know the exceptions, check substitution results, and fail closed.

- `man 1 bash` on `set` and `trap`
- `man 1 mktemp`

## Navigation

Previous: [User input with read](08-user-input-and-read.md)
Next: [Debugging and ShellCheck](10-debugging-and-shellcheck.md)
Module: [Module 11 overview](README.md)
