---
title: Debugging and ShellCheck
module: 11
lesson: 10
difficulty: intermediate
time: 25 minutes
prerequisites: [11-09]
---

# Debugging and ShellCheck

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.09 |

## What you will be able to do

- Trace a script with `bash -x` and a useful `PS4`.
- Read ShellCheck's categories and fix the important ones first.
- Reproduce a bug with a minimal script rather than guessing.
- Write scripts that are testable by design.

## Why it matters

Shell bugs are usually not logic errors but expansion errors, and both tools show you exactly what the shell did. A trace answers "which argument did it actually get"; ShellCheck answers "which of the sixty known footguns is in here".

## In plain language

`-x` prints each command after expansion, with a prefix you control. ShellCheck reads the script statically and cites the rule number for each warning.

## Technically

`bash -x script` traces to stderr. `PS4="+${LINENO}: "` puts the line number in the trace. `set -v` prints the input lines instead of the expanded commands. `shopt -s expand_aliases` and `set -n` are occasionally useful.

ShellCheck severity: error, warning, info, style, note. `-S warning` filters; `-f gcc` gives editor-compatible output; `-e SC2086` suppresses one rule (do that rarely and with a comment).

## Diagram

```mermaid
flowchart LR
    S[script] --> X["bash -x: what ran"]
    S --> C["shellcheck: what is wrong"]
    X --> F[fix]
    C --> F
```

Trace for behaviour, lint for known traps.

## Commands

### A trace you can read

```bash
bash -x -c 'x=1; y=$((x+2)); echo "y=$y"'
bash -c 'PS4="+${LINENO}: "; set -x; v=42; echo "$v"'
```

```text
+ x=1
+ y=3
+ echo y=3
y=3
+1: v=42
+1: echo 42
42
```

Line by line: the trace shows the command after expansion, which is why `echo y=3` appears rather than `echo "y=$y"`. With `PS4` including `LINENO`, each line is attributed to its source line.

### ShellCheck on a bad script

```bash
shellcheck -f gcc bad.sh
```

```text
bad.sh:2:10: error: Iterating over ls output is fragile. Use globs. [SC2045]
bad.sh:3:8: note: Double quote to prevent globbing and word splitting. [SC2086]
bad.sh:5:6: note: Double quote to prevent globbing and word splitting. [SC2086]
bad.sh:8:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
bad.sh:9:6: warning: Use semicolon or linefeed before 'done' (or quote to make it literal). [SC1010]
```

Line by line: SC2045 is the `for f in $(ls)` pattern from lesson 11.05; SC2086 is unquoted expansion; SC2164 is an unchecked `cd`; SC1010 flags a `done` that the parser reads as an argument. Each cites a rule you can look up, which is how you learn the shell's edge cases systematically.

## Files and configuration

| Item | Purpose |
|---|---|
| `bash -x` | Trace expanded commands |
| `PS4` | Trace prefix |
| `set -v` | Echo input lines |
| `shellcheck -S warning` | Filter severity |
| `.shellcheckrc` | Project configuration |

## Guided walkthrough

1. Trace a loop with spaces in filenames.

   ```bash
   bash -x -c 'for f in $(printf "a b\n"); do echo "[$f]"; done' 2>&1 | head -6
   ```

2. Add line numbers to a real script's trace.

   ```bash
   bash -c 'PS4="+$LINENO: "; set -x; for i in 1 2; do echo $i; done' 2>&1 | head -6
   ```

3. Run ShellCheck over a directory.

   ```bash
   shellcheck -S warning scripts/*.sh | head -10
   ```

4. Suppress one rule with a reason.

   ```text
   # shellcheck disable=SC1091  # path is set at runtime
   source "$CONFIG_DIR/lib.sh"
   ```

## Common mistakes

### Tracing a script that handles secrets

Cause: it is the obvious debug step.

Fix: `-x` prints values, including tokens. Trace with dummy data, or mask with `PS4` and careful design.

### Suppressing warnings instead of fixing them

Cause: `-e SC2086` makes the output clean.

Fix: quote the expansion. Suppression belongs only where the warning is genuinely wrong, with a comment saying why.

### Debugging by adding echoes everywhere

Cause: it works, eventually.

Fix: `bash -x` plus a minimal reproduction gets there faster and leaves no debris.

### Testing only with clean input

Cause: the happy path is what you have.

Fix: test filenames with spaces, empty variables, and a failing command.

## Security notes

- `set -x` output is a leak vector in CI logs; never trace jobs that handle credentials.
- ShellCheck's SC2086 is also a security rule: unquoted expansion is where injection begins.
- Do not suppress warnings globally to "clean up" output; the suppression hides the class of bug you most need to see.
- Tracing shows arguments, which may include passwords passed on the command line.

## Who uses this

- System administrators: fixing scripts under pressure.
- DevOps engineers: linting in CI.
- Network engineers: debugging generated configuration.
- Security practitioners: injection findings.
- Support staff: escalating with a trace instead of a screenshot.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `shellcheck` | package | package |
| `bash -x` | same | same |
| Editor integration | varies | varies |

## Exercises

**Beginner.** Trace a three-line script and explain what each trace line shows.

**Intermediate.** Run ShellCheck on a script you have written, fix every warning, and note which rule taught you something.

**Challenge.** Take a script that fails only with filenames containing spaces, produce a five-line reproduction, and explain what the trace shows.

## Knowledge check

1. What does `bash -x` print?
2. What does `PS4` control?
3. What is SC2086 about?
4. Why is `for f in $(ls)` flagged?
5. When is suppressing a warning acceptable?

## Summary and further reading

Trace to see what the shell did; lint to find the traps you do not know yet. Both are cheap, and both beat guessing.

- `man 1 bash` on `-x` and `PS4`
- ShellCheck wiki: <https://www.shellcheck.net/wiki/>

## Navigation

Previous: [Error handling and set options](09-error-handling-and-set-options.md)
Next: [cron and at](11-cron-and-at.md)
Module: [Module 11 overview](README.md)
