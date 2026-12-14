---
title: Functions
module: 11
lesson: 06
difficulty: intermediate
time: 25 minutes
prerequisites: [11-05]
---

# Functions

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.05 |

## What you will be able to do

- Define and call functions with arguments.
- Use `local` so state cannot leak.
- Distinguish a function's output from its exit status.
- Build a small library and `source` it.

## Why it matters

Without functions, a script becomes a list of near-duplicate blocks, and a fix has to be made in six places. With functions, the script has names: what it does becomes readable, and testing becomes possible.

## In plain language

A function is a named block of commands. It receives arguments like a script, returns a status like a command, and prints output like any program.

## Technically

`name() { ...; }` defines it; `name arg1 arg2` calls it with `$1`, `$2` set inside. Variables are global unless declared `local`. `return N` sets the status; `echo` sets the output. Only one of those can be captured by `$( )`.

`source file` (or `. file`) runs a file in the current shell, so its functions and variables become available.

## Diagram

```mermaid
flowchart LR
    C[call: f arg] --> B[body with $1]
    B -->|echo| O[stdout, capturable]
    B -->|return N| S[status, in $?]
```

Output and status are different channels; use each for one purpose.

## Commands

### Output versus status

```bash
add() { echo $(( $1 + $2 )); }
echo "add=$(add 2 3)"
ret() { return 7; }
ret; echo "function-return=$?"
```

```text
add=5
function-return=7
```

Line by line: `add` communicates its result on stdout, which is why `$( )` captures it. `ret` communicates through its status, which is why the value appears in `$?` and not in the output. A function that both prints and returns is hard to use in either way.

### Scope

```bash
shadow() { local v=inner; echo "inside=$v"; }
v=outer; shadow; echo "outside=$v"
```

```text
inside=inner
outside=outer
```

Line by line: `local` makes `v` exist only inside the call. Without it, the function would overwrite the caller's variable, which is the classic "where did my loop counter go" bug.

## Files and configuration

| Item | Purpose |
|---|---|
| `f() { ...; }` | Definition |
| `local x` | Function scope |
| `return N` | Status |
| `source lib.sh` | Load definitions |
| `declare -f f` | Print a function |

## Guided walkthrough

1. Write a function with a default argument.

   ```bash
   greet() { local who=${1:-world}; printf 'hello %s\n' "$who"; }; greet; greet lab
   ```

2. Return a value through stdout.

   ```bash
   count_files() { find "$1" -maxdepth 1 -type f | wc -l; }; n=$(count_files /etc); echo "files=$n"
   ```

3. Use a status to signal failure.

   ```bash
   exists() { [ -e "$1" ]; }; exists /etc && echo "yes" || echo "no"
   ```

4. Put it in a library and source it.

   ```bash
   printf 'log() { printf "[%%s] %%s\\n" "$(date +%%H:%%M:%%S)" "$*"; }\n' > /tmp/lib.sh
   . /tmp/lib.sh; log "loaded"
   ```

## Common mistakes

### Variables leaking out of functions

Cause: `local` was forgotten.

Fix: declare every temporary `local`.

### Using `return` with a large number

Cause: it looks like a value.

Fix: `return` only carries 0-255. Use stdout for anything else.

### Calling before defining

Cause: scripts are read top to bottom.

Fix: define all functions first, then have a `main` at the bottom.

### Sourcing with a relative path

Cause: it works from the script's directory.

Fix: `source "$(dirname "$0")/lib.sh"` or install the library in a known place.

## Security notes

- `source` executes code in your shell with your privileges; never source a file from a writable directory.
- A function name can shadow a command; if your script defines `rm`, everything breaks in confusing ways.
- Libraries under `/usr/local/bin` must be root-owned; otherwise it is a privilege escalation path.
- Environment functions exported by a caller are a known injection vector in bash; keep `BASH_FUNC_*` out of privileged contexts.

## Who uses this

- System administrators: reusable script libraries.
- DevOps engineers: shared pipeline helpers.
- Network engineers: configuration generators.
- Security practitioners: reviewing sourced code.
- Support staff: understanding a script's structure.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `local` | bash | bash |
| `source` | bash builtin | bash builtin |
| `/etc/profile.d` libraries | supported | supported |

## Exercises

**Beginner.** Write a function that takes a name and prints a greeting, with a default.

**Intermediate.** Write a `die()` function that prints to stderr and exits with a given status, and use it in three places.

**Challenge.** Refactor a script you have written into functions with a `main`, and explain what became testable that was not before.

## Knowledge check

1. How does a function return a value?
2. What does `local` prevent?
3. What is the maximum value `return` can carry?
4. What does `source` do?
5. Why define functions before use?

## Summary and further reading

Functions give structure: arguments in, output or status out, and no leaked variables. Put them at the top, keep them single-purpose, and source libraries rather than duplicating.

- `man 1 bash` section on FUNCTIONS
- `man 1 bash` on the `source` builtin

## Navigation

Previous: [Loops](05-loops.md)
Next: [Arrays](07-arrays.md)
Module: [Module 11 overview](README.md)
