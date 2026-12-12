---
title: Standard input, output and error
module: 03
lesson: 04
difficulty: beginner
time: 25 minutes
prerequisites: [03-03]
---

# Standard input, output and error

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 03.03 |

## What you will be able to do

- Name the three standard streams and their file descriptors.
- Predict which stream a message goes to, without looking at the source.
- Explain why errors and normal output are separated, and what breaks when they are not.
- Use `/dev/null` deliberately.

## Why it matters

A script that writes errors to standard output contaminates a data file. A pipeline that hides errors makes a failure look like an empty result. Both are stream mistakes, and both are invisible until something downstream is wrong.

In an incident, knowing which channel a message used decides whether you find it at all.

## In plain language

Every command has three channels: one for what it reads, one for what it produces, one for what goes wrong.

They are separate so that you can send the results somewhere useful and still see the complaints on your screen.

## Technically

When a process starts, it inherits three open file descriptors:

| Number | Name | Default |
|---|---|---|
| 0 | standard input | your keyboard or the previous command in a pipeline |
| 1 | standard output | your terminal |
| 2 | standard error | your terminal |

Descriptors are small integers referring to entries in the process's file descriptor table. Redirection changes that table; it does not change the program. A program writing to descriptor 1 does not know or care whether that is a terminal, a file or a pipe.

Buffering differs: output to a terminal is usually line-buffered, output to a file is block-buffered, and standard error is unbuffered. That is why an error appears immediately while the normal output may still be waiting in a buffer.

## Diagram

```mermaid
flowchart LR
    K[Keyboard] -->|fd 0| P[Process]
    P -->|fd 1 stdout| T[Terminal or file or pipe]
    P -->|fd 2 stderr| T2[Terminal, independently redirectable]
    T --> D[Data consumer]
    T2 --> L[Log or screen]
```

Two output channels, one input channel, each redirected independently.

## Commands

### Separating the streams

```bash
ls /nope > out.txt 2> err.txt
wc -c < out.txt
head -1 err.txt
```

```text
0
ls: cannot access '/nope': No such file or directory
```

Line by line: nothing was written to standard output, so `out.txt` is empty, shown by `0` bytes. The error went to descriptor 2, and `head -1 err.txt` shows it. If you had used `> out.txt` alone, the error would still have appeared on your terminal, because only descriptor 1 was redirected.

### `/dev/null`

```bash
command_that_complains 2> /dev/null
grep -q pattern file 2>/dev/null
```

`/dev/null` discards whatever is written to it. Redirecting stderr there is common when a command's noise is expected; redirecting stdout there is how you test only an exit status.

### Reading from standard input

```bash
tr 'a-z' 'A-Z' < users.csv | head -2
cat access.log | wc -l
```

```text
ID,NAME,ROLE,ACTIVE
1,ADAMS,SYSADMIN,TRUE
```

Line by line: `<` attaches the file to descriptor 0, so `tr` reads the file as its input. The second line is the classic useless-use-of-`cat`: `wc -l < access.log` is cheaper, and `wc -l access.log` is cheapest when the tool accepts filenames.

## Files and configuration

| Path | Purpose |
|---|---|
| `/dev/null` | Discards writes, returns end-of-file on read |
| `/dev/stdin`, `/dev/stdout`, `/dev/stderr` | Convenience paths to the three descriptors |
| `/proc/<pid>/fd/` | The descriptor table of a running process |

## Guided walkthrough

1. Separate the two output channels.

   ```bash
   ls /nope > /tmp/out.txt 2> /tmp/err.txt
   wc -c < /tmp/out.txt; cat /tmp/err.txt
   ```

2. Send only the error away and keep the output.

   ```bash
   ls /usr/bin/../../usr 2>/dev/null | head -2
   ```

3. Read a file through standard input.

   ```bash
   wc -l < ~/lab/text/access.log
   ```

4. Inspect the descriptors of a running process.

   ```bash
   sleep 30 & sleep 1; ls -l /proc/$!/fd; kill %1
   ```

5. Show that `2>` after a pipe affects only the last command.

   ```bash
   cat /nope | wc -l 2>/dev/null
   ```

## Common mistakes

### `2>&1 > file` sends the error to the terminal

Cause: redirections are evaluated left to right; `2>&1` copies the current destination of 1, which is still the terminal.

Fix: `> file 2>&1`, in that order, or `&> file` in bash.

### A pipeline hides failures

Cause: the exit status of a pipeline is the last command's.

Fix: `set -o pipefail` in scripts, and check each stage's input.

### `cat file | wc -l` when `wc -l file` works

Cause: habit.

Fix: pass the filename when the tool accepts one. Pipes are for transformation, not for transport.

### Empty results that are actually errors

Cause: stderr discarded with `2>/dev/null` while diagnosing.

Fix: only discard noise you understand; during diagnosis, keep stderr.

## Security notes

- Environment and file descriptors can leak data between processes; `/proc/<pid>/fd` is readable by the owner and root.
- Redirecting to a predictable file in `/tmp` allows a symlink attack; use `mktemp`.
- A tool that writes secrets to stderr ends up in logs; check before enabling verbose modes.

## Who uses this

- System administrators: separating data from diagnostics in cron jobs.
- DevOps engineers: pipelines depend on a clean stdout.
- Network engineers: device output splits the same way, though vendor shells vary.
- Security practitioners: log injection often abuses the stdout/stderr split.
- Support staff: "the error says" versus "the output says" is a real distinction.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Shell for cron | `/bin/sh` (dash) | `/bin/sh` (bash) |
| `&>` operator | bash only | bash only |
| `\|&` operator | bash 4 or later | bash 4 or later |

## Exercises

**Beginner.** Send a command's error to one file and its output to another, and prove both files exist.

**Intermediate.** Explain, with an example, why `> file 2>&1` and `2>&1 > file` differ.

**Challenge.** A nightly job reports success and produces an empty result file. List four stream-related causes and the check that would identify each.

## Knowledge check

1. Which descriptor numbers are stdin, stdout and stderr?
2. Why is stderr usually unbuffered?
3. What does `/dev/null` do on read?
4. Why is `cat file | wc -l` considered poor style?
5. What does `set -o pipefail` change?

## Summary and further reading

Three descriptors, three defaults, independent redirection. Errors separate from data is a design that lets pipelines work; keep it, and use `2>&1` in the correct order when you must merge them.

- POSIX definitions: <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap03.html>
- bash redirection: <https://www.gnu.org/software/bash/manual/html_node/Redirections.html>

## Navigation

Previous: [echo, printf and escaping](03-echo-printf-and-escaping.md)
Next: [Redirection](05-redirection.md)
Module: [Module 03 overview](README.md)
