---
title: Loops
module: 11
lesson: 05
difficulty: beginner
time: 25 minutes
prerequisites: [11-04]
---

# Loops

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 11.04 |

## What you will be able to do

- Iterate safely over globs, lists and command output.
- Read a file line by line without losing data.
- Use `find -print0` and `read -d ''` for arbitrary filenames.
- Stop a loop or skip an iteration deliberately.

## Why it matters

Loops over filenames are the most common shell bug class: an unquoted expansion or `for f in $(ls)` silently mangles every name with a space, and the script reports success.

## In plain language

`for` iterates words. `while read` iterates lines. If the data can contain spaces, neither naive form is safe, and the fix is quoting plus a null separator.

## Technically

| Form | Safe for spaces | Notes |
|---|---|---|
| `for f in "$@"` | yes | parameters |
| `for f in /dir/*` | yes | glob expands per name |
| `for f in $(ls)` | no | splits on whitespace |
| `while IFS= read -r line` | yes | line-based |
| `find -print0 \| while read -d ''` | yes | any bytes |

`IFS=` prevents trimming, `-r` prevents backslash interpretation, `-d ''` sets the NUL delimiter.

## Diagram

```mermaid
flowchart LR
    D[data source] --> F{contains spaces?}
    F -->|no| W[for word in list]
    F -->|yes| Q["for f in 'glob' or find -print0"]
```

Choose the form by the data, not by habit.

## Commands

### Loops and reading

```bash
for f in /lab/*.sh; do :; done
printf 'l1\nl2\nl3\n' > lines.txt
while IFS= read -r line; do echo "read:[$line]"; done < lines.txt
mkdir -p 'sp ace'; touch 'sp ace/f1' 'sp ace/f2'
find . -name 'f*' -print0 | while IFS= read -r -d '' p; do echo "found:[$p]"; done
```

```text
read:[l1]
read:[l2]
read:[l3]
found:[./sp ace/f1]
found:[./sp ace/f2]
```

Line by line: the first `for` produces no output (it only counts matches); everything printed comes from the `read` and `find` forms. The glob form handles spaces because the shell expands it per match, never splitting. The `read` form preserves the whole line because `IFS=` stops trimming and `-r` stops backslash processing. The `find -print0` form survives spaces and even newlines in names, because NUL is the one byte a filename cannot contain.

### break and continue

```bash
for i in 1 2 3 4 5; do
  [ "$i" -eq 3 ] && continue
  [ "$i" -eq 5 ] && break
  echo "processed $i"
done
```

```text
processed 1
processed 2
processed 4
```

Line by line: `continue` skips an iteration; `break` leaves the loop. In nested loops, `break 2` leaves two levels.

## Files and configuration

| Item | Purpose |
|---|---|
| `find -print0` | NUL-separated names |
| `xargs -0` | Feed NUL-separated names |
| `while read -r` | Line-based input |
| `seq`, `{1..10}` | Numeric ranges |
| `until cmd` | Loop until success |

## Guided walkthrough

1. Iterate a glob and show the count.

   ```bash
   n=0; for f in /etc/hostname*; do n=$((n+1)); done; echo "matched $n"
   ```

2. Read a file with a trailing line missing.

   ```bash
   printf 'a\nb' > /tmp/nt; while IFS= read -r l || [ -n "$l" ]; do echo "[$l]"; done < /tmp/nt
   ```

3. Process output of a command safely.

   ```bash
   find /etc -maxdepth 1 -name '*.conf' -print0 | while IFS= read -r -d '' f; do wc -l "$f"; done | head -3
   ```

4. Loop until a condition.

   ```bash
   i=0; until [ "$i" -ge 3 ]; do i=$((i+1)); done; echo "until reached $i"
   ```

## Common mistakes

### `for f in $(ls dir)`

Cause: it is the most-copied line on the internet.

Fix: `for f in dir/*`. `$(ls)` breaks on spaces and runs a subprocess for nothing.

### `read line` without `-r`

Cause: the variable name is the only thought.

Fix: `IFS= read -r line`; otherwise backslashes vanish and leading whitespace is trimmed.

### The last line of a file is lost

Cause: `read` fails on a final line without a newline.

Fix: `while IFS= read -r l || [ -n "$l" ]`.

### Variables set inside a pipe loop vanish

Cause: each side of a pipe runs in a subshell.

Fix: use process substitution `< <(find ...)` or write results to a file.

## Security notes

- Filename injection is real: a hostile filename can become a command with `for f in $(cmd)` when the names contain shell metacharacters.
- Never trust filenames; operate on the file descriptor you opened.
- Loop over `find -print0` and `xargs -0` when transferring data between tools.
- Unlimited retry loops without a cap are a denial of service against your own infrastructure.

## Who uses this

- System administrators: batch operations.
- DevOps engineers: iterating over artifacts.
- Network engineers: applying configuration to many devices.
- Security practitioners: processing untrusted filenames.
- Support staff: fixing loops that skip files.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `find -printf` | GNU find | GNU find |
| `read -d` | bash | bash |
| `xargs -0` | findutils | findutils |

## Exercises

**Beginner.** Loop over files in a directory and print the size of each, safely.

**Intermediate.** Read `/etc/passwd` and print the username and shell for each line.

**Challenge.** Write a loop that handles filenames containing spaces, newlines and quotes, and prove it with three deliberately hostile names.

## Knowledge check

1. Why is `for f in $(ls)` unsafe?
2. What do `IFS=` and `-r` each prevent in `read`?
3. What is the one byte a filename cannot contain?
4. How do you keep loop variables after a `find` pipe?
5. What does `break 2` do?

## Summary and further reading

Globs and NUL separators are the safe iteration forms; `$(ls)` is the bug. Read lines with `IFS= read -r`, and handle the missing final newline.

- `man 1 bash` section on LOOPS
- `man 1 find`, `man 1 xargs`

## Navigation

Previous: [Conditionals and tests](04-conditionals-and-tests.md)
Next: [Functions](06-functions.md)
Module: [Module 11 overview](README.md)
