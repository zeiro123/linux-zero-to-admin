---
title: Variables and quoting
module: 11
lesson: 02
difficulty: beginner
time: 25 minutes
prerequisites: [11-01]
---

# Variables and quoting

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.01 |

## What you will be able to do

- Assign, export and mark variables readonly deliberately.
- Choose between single quotes, double quotes and no quotes with a reason.
- Use command substitution and arithmetic expansion correctly.
- Explain why unquoted expansion is the most common shell bug.

## Why it matters

Unquoted variables split on whitespace and expand as globs. That single rule explains most scripts that break on filenames with spaces, most injection bugs in shell, and most of what ShellCheck warns about.

## In plain language

Single quotes are literal. Double quotes expand variables but keep the result as one word. No quotes split the result into words and expand wildcards.

## Technically

| Form | Expansion | Word splitting | Glob |
|---|---|---|---|
| `'text $v'` | none | no | no |
| `"text $v"` | yes | no | no |
| `$v` | yes | yes | yes |

`export` puts a variable in the environment of children; without it, it is a shell variable only. `readonly` prevents reassignment. `$(( ))` is arithmetic; `$( )` is command substitution. `${var:-default}` supplies a value when unset.

## Diagram

```mermaid
flowchart LR
    V["v='two words'"] --> Q{"$v"}
    Q -->|unquoted| S[two words as two arguments]
    Q -->|quoted| O[one argument]
```

Quoting decides how many arguments the next command sees.

## Commands

### The whole lesson in six lines

```bash
v="two words"
printf 'unquoted: [%s]\n' $v
printf 'quoted:   [%s]\n' "$v"
echo 'single: $v stays literal'
echo "double: $v expands"
echo "subst: $(echo nested)"
echo "arith: $((3*7))"
```

```text
unquoted: [two]
unquoted: [words]
quoted:   [two words]
single: $v stays literal
double: two words expands
subst: nested
arith: 21
```

Line by line: `printf` was given two arguments by the unquoted expansion and printed two lines; with quotes it received one argument and printed one. `$((3*7))` is evaluated by the shell, not passed to a command.

### Defaults and errors

```bash
echo "${UNSET_VAR:-fallback}"
set -u; echo "$UNSET_VAR"
```

```text
fallback
bash: UNDEFINED_VAR: unbound variable
```

Line by line: `:-` supplies a fallback without changing the variable; with `set -u` an unset variable is an error rather than an empty string, which is how missing configuration is caught early.

## Files and configuration

| Syntax | Purpose |
|---|---|
| `export V=1` | Environment for children |
| `readonly V=1` | No reassignment |
| `local V=1` | Function scope |
| `${V:-x}` | Default if unset or empty |
| `${V:?msg}` | Error if unset |
| `${#V}` | Length |

## Guided walkthrough

1. Show the three quoting forms.

   ```bash
   f="a b.txt"; printf '<%s>\n' $f; printf '<%s>\n' "$f"; printf '<%s>\n' '$f'
   ```

2. Prove export scope.

   ```bash
   inner=1; export outer=2; bash -c 'echo "inner=${inner:-unset} outer=${outer:-unset}"'
   ```

3. Use a default and an error.

   ```bash
   echo "${MISSING:-default}"; ( unset X; echo "${X:?X is required}" ) 2>&1 | tail -1
   ```

4. Show arithmetic versus a command.

   ```bash
   x=6; echo $((x/2)); echo "x/2"
   ```

## Common mistakes

### `rm -rf $DIR/`

Cause: it looked fine with a simple directory name.

Fix: `rm -rf -- "${DIR:?}/"`. The `:?` refuses to run when `DIR` is empty, which turns a catastrophic bug into an error message.

### Command substitution quoted wrongly

Cause: `output=$(cmd)` is right, but `"$(cmd)"` is forgotten later.

Fix: quote every expansion that will be an argument.

### `export` forgotten

Cause: it works in the interactive shell.

Fix: child processes, cron and systemd see only exported variables.

### Numeric comparison of unquoted values

Cause: it appears to work.

Fix: quote in `[ ]`, or use `(( ))` for arithmetic.

## Security notes

- Unquoted expansion is a command injection vector: `$( )` output containing `;` or `$()` from an untrusted source becomes syntax when re-evaluated with `eval`.
- Never `eval` untrusted data; prefer arrays and `printf`.
- Environment variables inherited from a caller can override defaults; use `:?` for anything that must be set.
- Secrets in variables are visible in `/proc/<pid>/environ` to root; pass them by file when you can.

## Who uses this

- System administrators: everyday scripting.
- DevOps engineers: pipeline steps.
- Network engineers: device configuration templates.
- Security practitioners: injection classes.
- Support staff: fixing scripts that break on odd filenames.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `/bin/sh` | dash | bash |
| `${var:?}` | POSIX | POSIX |
| `[[ ]]` | bash only | bash only |

## Exercises

**Beginner.** Demonstrate the difference between `$v` and `"$v"` with a value containing a space.

**Intermediate.** Write a script that refuses to run if `TARGET` is unset, without any `if`.

**Challenge.** Write three versions of a loop over filenames with spaces: one broken, one fixed with quoting, one fixed with `find -print0`, and explain the trade-offs.

## Knowledge check

1. Which quoting form expands variables but keeps one argument?
2. What does `export` change?
3. What does `${V:-x}` do when `V` is empty?
4. Why is unquoted expansion a security issue?
5. What does `readonly` prevent?

## Summary and further reading

Quoting decides argument boundaries, and argument boundaries decide correctness and safety. Quote every expansion, use `:?` for required settings, and let arithmetic stay in `(( ))`.

- `man 1 bash` sections on QUOTING and PARAMETERS
- `man 1 printf`

## Navigation

Previous: [Shebang and execution](01-shebang-and-execution.md)
Next: [Arguments and exit codes](03-arguments-and-exit-codes.md)
Module: [Module 11 overview](README.md)
