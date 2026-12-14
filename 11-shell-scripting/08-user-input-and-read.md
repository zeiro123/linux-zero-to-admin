---
title: User input with read
module: 11
lesson: 08
difficulty: beginner
time: 20 minutes
prerequisites: [11-07]
---

# User input with read

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 11.07 |

## What you will be able to do

- Prompt for input with a default and a timeout.
- Read secrets without echoing them.
- Validate input before using it.
- Read from a pipe as well as from a terminal.

## Why it matters

Interactive scripts are used by people under time pressure during incidents. A prompt with no default, no timeout and no validation turns a two-second task into a support call.

## In plain language

`read` takes a line from standard input into variables. Options change the prompt, whether the input is echoed, and whether `read` waits forever.

## Technically

| Option | Effect |
|---|---|
| `-r` | Do not treat backslash as escape |
| `-p 'text'` | Prompt, only when stdin is a terminal |
| `-s` | Do not echo (secrets) |
| `-t N` | Timeout in seconds |
| `-n N` | Read N characters |
| `-a arr` | Read into an array |
| `-d X` | Delimiter other than newline |

Always use `-r`: without it, a backslash disappears.

## Diagram

```mermaid
flowchart LR
    T[tty or pipe] --> R[read]
    R --> V[validated value]
    V -->|bad| E[error and re-prompt]
    V -->|good| U[use it]
```

Read, validate, then use.

## Commands

### Prompt, secret, timeout

```bash
printf 'answer\n' | { read -r -p "prompt: " a; echo "got=[$a]"; }
printf 'secret\n' | { read -r -s s; echo "read silently, len=${#s}"; }
timeout 2 bash -c 'read -r -t 1 x || echo "timed out as expected"'
```

```text
got=[answer]
read silently, len=6
timed out as expected
```

Line by line: `-p` printed nothing here because stdin was a pipe, not a terminal: prompts are for humans, not for pipes. `-s` suppressed the echo while still capturing the value, and its length proves it arrived. `-t 1` returned a failure status after a second, which is what a script should check.

### Defaults and validation

```bash
read -r -p "count [10]: " n; n=${n:-10}
case $n in ''|*[!0-9]*) echo "not a number" >&2; exit 2;; esac
echo "using $n"
```

Line by line: the prompt suggests a default, `${n:-10}` applies it when the answer is empty, and the `case` pattern rejects anything containing a character outside 0-9. Zero is accepted because it is a digit; an empty answer never reaches the pattern, since the default was already substituted.

## Files and configuration

| Item | Purpose |
|---|---|
| `read` | Read a line |
| `/dev/tty` | Prompt even when stdin is a pipe |
| `IFS=` | Preserve leading whitespace |
| `select` | Simple menu |

## Guided walkthrough

1. Ask with a default.

   ```bash
   printf '\n' | { read -r -p "name [lab]: " who; echo "hello ${who:-lab}"; }
   ```

2. Ask on the terminal even when the script is piped.

   ```bash
   read -r -p "confirm: " c < /dev/tty
   ```

3. Read a password and confirm it matches.

   ```bash
   printf 'abc\nabc\n' | { read -r -s p1; echo; read -r -s p2; echo; [ "$p1" = "$p2" ] && echo "match"; }
   ```

4. Read a comma-separated answer into an array.

   ```bash
   printf 'a,b,c\n' | { IFS=, read -ra parts; echo "${#parts[@]} ${parts[1]}"; }
   ```

## Common mistakes

### Prompt invisible in a pipeline

Cause: `-p` writes to stderr only when stdin is a terminal.

Fix: write your own prompt with `printf` when the input might come from a pipe.

### Backslashes lost

Cause: `read` without `-r`.

Fix: always `read -r`.

### Script hangs waiting for input in cron

Cause: `read` blocks forever with no terminal.

Fix: `-t`, or check `[ -t 0 ]` before prompting and use a default otherwise.

### Password left on screen or in history

Cause: `-s` was forgotten.

Fix: `read -r -s`, then `echo` to move to a new line.

## Security notes

- `-s` does not protect against a keylogger or a terminal that logs; it only stops the echo.
- Values read from a terminal can contain anything; validate before use, especially in paths and commands.
- `read` into a variable then `eval` is an injection path; there is no reason to `eval` user input.
- A prompt that reveals whether a username exists is an information leak in a login helper.

## Who uses this

- System administrators: interactive maintenance scripts.
- DevOps engineers: confirmation prompts in risky operations.
- Network engineers: configuration wizards.
- Security practitioners: input validation and secret handling.
- Support staff: scripts that "just hang".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `read -p` | bash | bash |
| `read -t` | bash | bash |
| `/dev/tty` | present | present |

## Exercises

**Beginner.** Ask for a name with a default and print it.

**Intermediate.** Ask for a number, reject non-numeric input with exit code 2, and loop until valid.

**Challenge.** Write a confirmation prompt that requires the exact word `yes`, times out after ten seconds with a safe default, and works both interactively and when the script's stdout is redirected.

## Knowledge check

1. Why is `-r` always used?
2. What does `-s` do, and what does it not do?
3. What does `-p` require to be useful?
4. What does `-t` change?
5. Why must input be validated?

## Summary and further reading

`read -r` with a prompt, a default and a timeout is a usable prompt; `-s` for secrets; validation before use. Prompts belong on a terminal, not in a pipeline.

- `man 1 bash` on `read`
- `man 1 tty`

## Navigation

Previous: [Arrays](07-arrays.md)
Next: [Error handling and set options](09-error-handling-and-set-options.md)
Module: [Module 11 overview](README.md)
