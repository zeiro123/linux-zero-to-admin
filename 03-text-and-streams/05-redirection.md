---
title: Redirection
module: 03
lesson: 05
difficulty: beginner
time: 30 minutes
prerequisites: [03-04]
---

# Redirection

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 03.04 |

## What you will be able to do

- Use `>`, `>>`, `<`, `2>`, `2>&1`, `&>` and `n>&m` correctly, in the right order.
- Predict exactly which file each stream reaches before running the command.
- Protect existing files from accidental truncation with `set -C`.
- Explain truncation versus append, and why `>>` is the safe default in logs.

## Why it matters

`>` truncates before the command runs. A single misplaced redirect can empty the file you were trying to read: `grep pattern file > file` results in an empty file every time. Understanding evaluation order turns that from a mystery into a rule you can apply.

Scripts that redirect in the wrong order lose their error messages and fail silently, which is worse than failing.

## In plain language

Redirection is plumbing: it connects a command's channels to files instead of the screen.

`>` empties the bucket first, then fills it. `>>` adds to what is already there. Getting those two the wrong way round destroys data without any error message.

## Technically

The shell performs redirections before it executes the command, left to right. Each redirection opens a file and duplicates the descriptor.

| Operator | Effect |
|---|---|
| `> file` | Truncate and write stdout |
| `>> file` | Append stdout |
| `< file` | Read stdin |
| `2> file` | Redirect stderr |
| `2>&1` | Make stderr a copy of the current stdout |
| `&> file` | Both, bash extension, equivalent to `> file 2>&1` |
| `n>&m` | Duplicate descriptor m onto n |
| `>\| file` | Truncate even when `noclobber` is set |
| `<> file` | Open for reading and writing |

Because `2>&1` copies *the current destination* of descriptor 1, its position relative to `> file` decides the result. This is the single most important ordering rule in shell.

## Diagram

```mermaid
flowchart LR
    A["> file 2>&1"] --> B[1 to file, then 2 copies 1: both to file]
    C["2>&1 > file"] --> D[2 copies terminal, then 1 to file: stderr to screen]
```

Same two operators, opposite results, because evaluation is left to right.

## Commands

### Truncate and append

```bash
echo first > log.txt
echo second >> log.txt
cat log.txt
```

```text
first
second
```

Line by line: the first command created the file; the second appended. Repeating the first command instead would leave only `second`.

### Redirecting stderr

```bash
ls /nope > both.txt 2>&1
head -1 both.txt
```

```text
ls: cannot access '/nope': No such file or directory
```

Line by line: `> both.txt` sends stdout to the file, then `2>&1` makes stderr follow stdout, so the error lands in the file. Reverse the order and the error goes to the terminal instead.

### Reading input

```bash
tr 'a-z' 'A-Z' < users.csv | head -2
```

```text
ID,NAME,ROLE,ACTIVE
1,ADAMS,SYSADMIN,TRUE
```

Line by line: `<` attaches the file to stdin, so `tr` reads it as if typed.

### Protecting files

```bash
set -C
echo test > existing.txt
```

With `noclobber` set, the second command fails with `cannot overwrite existing file`, which is the shell refusing to truncate. `>|` overrides it deliberately.

## Files and configuration

| Setting | Effect |
|---|---|
| `set -C` / `set -o noclobber` | Refuse `>` on existing files |
| `set +C` | Allow it again |
| `ulimit -f` | Limit the size of files a process can create |

## Guided walkthrough

1. Demonstrate truncation versus append.

   ```bash
   echo one > /tmp/r.txt; echo two >> /tmp/r.txt; cat /tmp/r.txt
   ```

2. Show the ordering rule.

   ```bash
   ls /nope > /tmp/a.txt 2>&1; cat /tmp/a.txt
   ls /nope 2>&1 > /tmp/b.txt; echo "(b: $(wc -c < /tmp/b.txt) bytes)"
   ```

3. Copy a file through stdin.

   ```bash
   tr 'a-z' 'A-Z' < ~/lab/text/users.csv > /tmp/upper.csv; head -2 /tmp/upper.csv
   ```

4. Turn on `noclobber` and watch it refuse.

   ```bash
   set -C; echo x > /tmp/upper.csv; set +C
   ```

5. Redirect a block of commands.

   ```bash
   { echo a; echo b; } > /tmp/block.txt; cat /tmp/block.txt
   ```

## Common mistakes

### A file is empty after `grep pattern file > file`

Cause: the shell truncated the output file before `grep` read it.

Fix: write to a temporary file and move it, or use `sponge` from moreutils. `grep pattern file > file.tmp && mv file.tmp file` is the portable form.

### Errors missing from the log

Cause: `2>&1` placed before `>`.

Fix: `> file 2>&1`, or `&> file`.

### `bash: file: cannot overwrite existing file`

Cause: `noclobber` is set.

Fix: `>|` to override deliberately, or remove the file first after checking what it is.

### Redirecting inside a loop truncates every iteration

Cause: `> file` inside the loop body.

Fix: redirect the loop as a block: `for ...; do ...; done > file`.

## Security notes

- `>` on a symlink follows it, so a redirect in `/tmp` can overwrite a file elsewhere; `noclobber` and `mktemp` reduce the risk.
- Log files written by root through a redirect inherit root ownership and default permissions; set `umask` in the script.
- Never redirect into a file that holds evidence or audit data; truncation destroys it.

## Who uses this

- System administrators: cron output, log capture, script diagnostics.
- DevOps engineers: build logs and artefacts.
- Network engineers: saving device output to a file.
- Security practitioners: redirecting audit output safely and immutably.
- Support staff: "send me the output" is a redirection request.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `&>` support | bash | bash |
| `noclobber` default | off | off |
| Shell in cron | dash | bash |

## Exercises

**Beginner.** Capture both streams of a failing command into one file, then prove the file contains the error.

**Intermediate.** Prove the ordering rule with two commands and explain the byte counts of each file.

**Challenge.** Write a script that regenerates a report without ever truncating the previous one: it must write to a temporary file, verify it is non-empty, and only then replace the old report.

## Knowledge check

1. What happens to an existing file when `>` is used?
2. Why does `2>&1 > file` differ from `> file 2>&1`?
3. What does `set -C` do, and how do you override it once?
4. How do you redirect a whole loop without truncating each iteration?
5. Why is redirecting into a symlink in `/tmp` risky?

## Summary and further reading

Redirection rewires descriptors before the command runs, left to right. `>` truncates, `>>` appends, `2>&1` copies the current stdout, and order matters. Use `noclobber`, temporary files and block redirection to avoid destroying data.

- bash redirections: <https://www.gnu.org/software/bash/manual/html_node/Redirections.html>
- POSIX shell command language: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html>

## Navigation

Previous: [Standard input, output and error](04-stdin-stdout-stderr.md)
Next: [Pipes](06-pipes.md)
Module: [Module 03 overview](README.md)
