---
title: tee and xargs
module: 03
lesson: 08
difficulty: intermediate
time: 25 minutes
prerequisites: [03-07]
---

# tee and xargs

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 03.07 |

## What you will be able to do

- Keep a copy of a stream while it continues to the next stage.
- Convert a list on stdin into arguments for a command.
- Use `-0` and `find -print0` so that filenames with spaces survive.
- Explain what `xargs` does when the list is empty, and why that can be dangerous.

## Why it matters

A pipeline that writes a report loses the raw data unless you copy it on the way past, which is `tee`. A command that accepts filenames as arguments, but is fed a list from `find`, needs `xargs`; done without `-0`, a file called `my report.txt` becomes two arguments and one of them does not exist.

The dangerous version is quiet: `xargs rm` with no input and no `-r` runs `rm` with no arguments, which is mostly harmless, but `xargs rm` with a partially expanded glob is not.

## In plain language

`tee` is a T-junction in the pipe: water goes both ways, to the next pipe and to a bucket.

`xargs` is a dispatcher: it takes a list and hands items to a command, usually several at a time.

## Technically

`tee` reads stdin, writes to stdout and to each named file. `-a` appends instead of truncating. It is often used to keep an intermediate result while continuing a pipeline.

`xargs` reads items from stdin, builds command lines, and executes the command. By default it splits on whitespace and quotes, which breaks filenames containing spaces. `-0` reads NUL-terminated input, matching `find -print0`. `-n` limits arguments per invocation, `-P` runs invocations in parallel, `-r` avoids running the command when input is empty.

## Diagram

```mermaid
flowchart LR
    A[producer] --> T[tee file]
    T --> B[next stage]
    T --> F[copy on disk]
    L[list on stdin] --> X[xargs -0]
    X --> C[command with many arguments]
```

`tee` duplicates a stream; `xargs` converts a stream into arguments.

## Commands

### tee

```bash
awk '{print $1}' access.log | sort -u | tee ips.txt | wc -l
```

```text
3
```

Line by line: `sort -u` produced three unique addresses, `tee` wrote them to `ips.txt` and passed them on, and `wc -l` counted three. Without `tee`, the count would appear and the list would be lost.

### xargs

```bash
printf 'a.txt\nb.txt\n' | xargs -n1 echo 'file:'
```

```text
file: a.txt
file: b.txt
```

Line by line: `-n1` runs `echo` once per item. Without `-n1`, both names would be passed to a single `echo` and printed on one line.

### Safe handling of odd filenames

```bash
find . -name '*.txt' -print0 | xargs -0 ls -l
```

Line by line: `-print0` separates results with NUL, which cannot appear in a filename; `-0` tells `xargs` to split on NUL. This pair is the only reliable way to pass arbitrary filenames.

## Files and configuration

| Option | Tool | Effect |
|---|---|---|
| `-a` | tee | Append rather than truncate |
| `-p` | tee | Ignore SIGINT, useful in pipelines you want to interrupt carefully |
| `-0` | xargs | NUL-separated input |
| `-n` | xargs | Arguments per command |
| `-P` | xargs | Parallel invocations |
| `-r` | xargs | Do not run on empty input |

## Guided walkthrough

1. Keep the intermediate result.

   ```bash
   awk '{print $1}' ~/lab/text/access.log | sort -u | tee /tmp/ips.txt | wc -l
   ```

2. Append instead of overwrite.

   ```bash
   printf 'extra\n' | tee -a /tmp/ips.txt > /dev/null; tail -2 /tmp/ips.txt
   ```

3. Convert a list into arguments.

   ```bash
   printf 'one two\n' | xargs -n1 echo item
   ```

4. Show the space problem and its fix.

   ```bash
   mkdir -p /tmp/xa && touch '/tmp/xa/my file.txt'
   find /tmp/xa -name '*.txt' | xargs -n1 echo; find /tmp/xa -name '*.txt' -print0 | xargs -0 -n1 echo
   ```

5. Show the empty-input case.

   ```bash
   printf '' | xargs echo "would run:"; printf '' | xargs -r echo "would run:"
   ```

## Common mistakes

### `xargs: unmatched single quote`

Cause: a filename contains a quote or space and the input was not NUL-separated.

Fix: `find ... -print0 | xargs -0 ...`.

### `tee` appends twice into the same file

Cause: the file is both the input and the tee target.

Fix: never tee into a file you are reading in the same pipeline.

### `xargs rm` runs with no arguments

Cause: empty input and no `-r`.

Fix: add `-r` for GNU xargs, and test with `echo` before `rm`.

### Parallel `xargs` corrupts shared output

Cause: `-P` interleaves writes from several processes.

Fix: write to separate files, or drop `-P` for output-sensitive commands.

## Security notes

- `xargs` executes whatever it is given; a filename beginning with `-` becomes an option. Use `--` where the command supports it, or `-0` with `find`.
- `xargs sh -c` with untrusted input is command injection. Pass arguments, do not build command strings.
- `tee` to a world-readable path can expose data from a privileged pipeline.

## Who uses this

- System administrators: keeping evidence while building a report.
- DevOps engineers: parallelising batch jobs safely.
- Network engineers: feeding device lists to commands.
- Security practitioners: safe bulk operations over collected artefacts.
- Support staff: saving output while still seeing it.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `xargs -r` | GNU findutils | GNU findutils |
| `xargs -0` | Yes | Yes |
| `tee -p` | GNU coreutils | GNU coreutils |

## Exercises

**Beginner.** Write a list of unique addresses to a file and print the count, in one pipeline.

**Intermediate.** Create a filename containing a space and show what `xargs` does with and without `-0`.

**Challenge.** Write a safe bulk rename for `.txt` files into `.md`, using `find -print0`, `xargs -0` and `mv`, and explain where it could still go wrong.

## Knowledge check

1. What does `tee` write, and where?
2. Why does `xargs` break on filenames with spaces?
3. What does `-print0` guarantee?
4. What does `-r` change?
5. Why is `xargs sh -c` dangerous with untrusted input?

## Summary and further reading

`tee` duplicates a stream so you keep the evidence; `xargs` turns a list into arguments. Use the NUL-separated pair for filenames, `-r` for empty input, and never build command strings from data.

- GNU `tee`: <https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html>
- `man 1 xargs`, which lists the options and the NUL-input guidance

## Navigation

Previous: [Here documents and here strings](07-here-documents-and-here-strings.md)
Next: [grep and regular expressions](09-grep-and-basic-regular-expressions.md)
Module: [Module 03 overview](README.md)
