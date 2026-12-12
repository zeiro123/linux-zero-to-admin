---
title: Pipes
module: 03
lesson: 06
difficulty: beginner
time: 25 minutes
prerequisites: [03-05]
---

# Pipes

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 03.05 |

## What you will be able to do

- Connect commands so that one's output becomes the next one's input.
- Explain why a pipeline's exit status is usually the last command's, and how to change that.
- Spot a pipeline that silently discards errors.
- Build a top-N report from a log in one line.

## Why it matters

The most useful administrative one-liners are pipelines: count requests per address, find the ten largest files, list failed logins by user. Each tool is small; the pipe is what turns them into an answer.

Pipelines also hide failures. A missing file in stage one produces an empty result in stage five, and the script reports success.

## In plain language

A pipe is a conveyor belt. The first machine puts something on it, the next machine picks it up, and so on until the last one drops the finished product where you can see it.

If the first machine jams, the belt keeps moving and the last machine reports "no items processed".

## Technically

`cmd1 | cmd2` runs both commands concurrently, connected by a pipe: a kernel buffer that cmd1 writes to and cmd2 reads from. There is no temporary file; the data flows as it is produced, with backpressure when the buffer fills.

Each command runs in its own subshell, which is why a variable set inside a pipeline stage is not visible afterwards. The exit status of the pipeline is the last command's status unless `pipefail` is set, which makes it non-zero if any stage failed.

If a reader exits early, for example `head` after ten lines, the writer receives `SIGPIPE` and usually terminates. That is normal, not an error.

## Diagram

```mermaid
flowchart LR
    A[awk prints field 1] -->|pipe buffer| B[sort]
    B -->|pipe| C[uniq -c]
    C -->|pipe| D[sort -rn]
    D --> E[terminal: top talkers]
```

Four small tools, one answer, no temporary files.

## Commands

### A top-N report

```bash
awk '{print $1}' access.log | sort | uniq -c | sort -rn
```

```text
      3 203.0.113.10
      2 198.51.100.7
      1 192.0.2.55
```

Line by line: `awk` prints the first whitespace-separated field, the client address. `sort` groups identical lines so `uniq -c` can count them; `uniq` only counts adjacent duplicates. The final `sort -rn` orders by count, numerically, descending. Reading it right to left is the trick: count, then order.

### Exit status

```bash
false | true; echo "status=$?"
set -o pipefail
false | true; echo "status=$?"
```

```text
status=0
status=1
```

Line by line: without `pipefail`, the pipeline reports the last command, which succeeded. With it, any failing stage fails the pipeline. Scripts that act on pipeline results should set it.

### Early exit

```bash
seq 1 100000 | head -3
```

```text
1
2
3
```

Line by line: `head` exits after three lines; `seq` receives `SIGPIPE` and stops. If `seq` reported an error, the shell would print `141`, the signal number plus 128. That is expected behaviour, not a fault.

## Files and configuration

| Setting | Effect |
|---|---|
| `set -o pipefail` | Pipeline fails if any stage fails |
| `PIPESTATUS` | Array of each stage's exit status, bash |
| `ulimit -p` | Pipe buffer size on some systems |

## Guided walkthrough

1. Build the top-talkers report step by step, checking each stage.

   ```bash
   awk '{print $1}' ~/lab/text/access.log | sort | uniq -c
   ```

2. Add the final sort.

   ```bash
   awk '{print $1}' ~/lab/text/access.log | sort | uniq -c | sort -rn | head -3
   ```

3. Show the exit status problem.

   ```bash
   cat /nonexistent | wc -l; echo "status=$?"
   ```

4. Show the fix.

   ```bash
   set -o pipefail; cat /nonexistent | wc -l; echo "status=$?"
   ```

5. List the statuses of each stage.

   ```bash
   cat /nonexistent | wc -l; echo "${PIPESTATUS[@]}"
   ```

## Common mistakes

### A failure is invisible because the last command succeeds

Cause: pipeline status is the last stage's.

Fix: `set -o pipefail` in scripts, and check `PIPESTATUS` when diagnosing.

### `uniq` counts nothing useful

Cause: input was not sorted, so duplicates are not adjacent.

Fix: always `sort` before `uniq`.

### A variable set inside a pipeline disappears

Cause: each stage runs in a subshell.

Fix: use process substitution or restructure; in bash, `while read` with input redirection instead of a pipe keeps the variable.

### `head` causes an error from the writer

Cause: `SIGPIPE` when the reader exits early.

Fix: ignore it, or avoid the pattern when the writer matters; `head` on a file rather than a stream avoids it.

## Security notes

- Pipelines can leak data into process listings if secrets are passed as arguments; pass them through stdin or a file.
- A pipeline into a privileged command still runs the first stages as you; do not assume a sudo at the end protects the beginning.
- Log data piped to a remote service is data leaving the host; check the destination.

## Who uses this

- System administrators: most daily one-liners.
- DevOps engineers: build pipelines in the shell sense and in CI.
- Network engineers: parsing device output.
- Security practitioners: log analysis without loading a database.
- Support staff: counting errors by type in a log.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `pipefail` default | off | off |
| `PIPESTATUS` | bash | bash |
| Shell for cron | dash, `pipefail` unavailable | bash |

## Exercises

**Beginner.** Produce a count of HTTP status codes from `access.log` with one pipeline.

**Intermediate.** Explain why `cat file | wc -l` gives the wrong impression when `file` is missing, and fix it.

**Challenge.** Build a one-line report of the top two client addresses and their counts, and explain what happens to the pipeline if `access.log` does not exist, with and without `pipefail`.

## Knowledge check

1. How does a pipe differ from a temporary file?
2. Why must input be sorted before `uniq -c`?
3. What does `pipefail` change?
4. Why does a variable set in a pipeline stage disappear?
5. What is `SIGPIPE`, and when is it normal?

## Summary and further reading

Pipes connect small tools into answers without temporary files. Remember the ordering requirement for `uniq`, the exit-status trap, and the subshell variable trap; set `pipefail` in anything that must fail honestly.

- bash pipelines: <https://www.gnu.org/software/bash/manual/html_node/Pipelines.html>
- `man 7 pipe` for the kernel behaviour

## Navigation

Previous: [Redirection](05-redirection.md)
Next: [Here documents and here strings](07-here-documents-and-here-strings.md)
Module: [Module 03 overview](README.md)
