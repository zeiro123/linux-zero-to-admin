# Lab 03: Answer five questions using only man pages

| | |
|---|---|
| Module | 01 |
| Time | 35 minutes |
| Environment | A lab machine with `man` and `man-pages` installed |

## Goal

Answer five practical questions from the local documentation, with no internet access, and record the page and section you used.

## Scenario

You are on a client's server, out of hours, with no internet access and no access to their documentation. You must answer five questions from what is installed.

## Setup

1. A lab machine with manual pages installed. If `man ls` fails, install `man-db` and `manpages` (Debian family) or `man-db` and `man-pages` (RHEL family).
2. A notes file: `~/lab/man-answers.txt`.

Expected result of setup: `man ls` opens and `q` returns you to the shell.

## Tasks

1. Which option makes `ls` sort by modification time, newest first?
2. Which file format lists the fields of `/etc/fstab`, and in which section is the page?
3. Which command reports the manual page file that would be displayed for `printf`, and what does the result tell you about the implementation?
4. Which section of the manual covers system calls, and which call creates a new process?
5. Which page documents the format of `/etc/passwd`?

## Hints

<details>
<summary>Hint 1</summary>

Inside `man`, press `/` and type a word from the question, then `n` for the next match. The OPTIONS section usually answers "which option".

</details>

<details>
<summary>Hint 2</summary>

File formats are in section 5. `man 5 fstab` is a shorter path than searching.

</details>

<details>
<summary>Hint 3</summary>

`man -w` prints the path. A path containing `rust-` or `gnu` tells you which implementation the page describes.

</details>

## Verification

For each answer, record three things: the command you ran, the page and section, and the answer in one line.

```bash
man -w ls
man 5 fstab | head -20
man 2 fork | head -5
```

Expected: a path for the first, a table of fields for the second, and a SYNOPSIS with `pid_t fork(void);` for the third.

## Solution

1. `man ls`, OPTIONS: `-t` sorts by modification time, newest first; `-r` reverses.
2. `man 5 fstab`: field descriptions are in the page body, one row per field.
3. `man -w printf` prints a path such as `/usr/share/man/man1/rust-printf.1.gz`, which shows the page documents the Rust implementation shipped on this system.
4. Section 2 covers system calls; `man 2 fork` describes creating a child process.
5. `man 5 passwd` documents the file format, while `man 1 passwd` documents the command.

If a page is missing, note which package provides it rather than concluding the command is undocumented.

## Cleanup

Keep the notes file; it becomes part of your personal reference.
