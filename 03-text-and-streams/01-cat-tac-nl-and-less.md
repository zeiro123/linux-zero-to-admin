---
title: cat, tac, nl and less
module: 03
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [02-12]
---

# cat, tac, nl and less

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 02 |

## What you will be able to do

- Read a file in the way that suits its size and purpose.
- Number lines for reference, and reverse a file when the newest line matters.
- Explain why `cat` on a large file is a mistake operators still make.
- Use `less` for search, and leave it without leaving your terminal in a strange state.

## Why it matters

A 2 GB log opened with `cat` fills the terminal scrollback, buries the prompt and sometimes stalls the session. The file is fine; the tool was wrong. Choosing between `cat`, `less`, `head` and `tail` is a small decision that decides whether you spend the next minute reading or waiting.

Numbering lines matters when you must tell a colleague "line 4127", and reversing matters when the answer is at the end of a log.

## In plain language

`cat` prints a file. `less` lets you walk through it. `head` and `tail` print the ends. `nl` adds line numbers.

For a shopping list, `cat` is perfect. For a phone book, you want `less`.

## Technically

`cat` reads files in order and writes their bytes to standard output. With no arguments it copies standard input to standard output, which is why it appears in pipelines and here documents.

`tac` writes the lines in reverse order, reading the whole file first, so it is not suitable for a stream that never ends.

`nl` numbers lines, with options for the width, separator and which lines to number.

`less` is a pager: it reads a file progressively and gives you navigation, search and the ability to follow a growing file. It does not load the whole file into memory, which is why it works on logs larger than RAM.

## Diagram

```mermaid
flowchart LR
    F[File on disk] --> C[cat: whole file to stdout]
    F --> L[less: paged, on demand]
    F --> H[head: first N lines]
    F --> T[tail: last N lines]
    F --> N[nl: numbered]
    F --> R[tac: reversed]
```

Six tools, one file, six different questions.

## Commands

### cat

```bash
cat -n users.csv
```

```text
     1	id,name,role,active
     2	1,adams,sysadmin,true
     3	2,bello,dev,true
     4	3,chen,support,false
     5	4,dube,security,true
```

Line by line: `-n` numbers every line, including blank ones. `-b` numbers only non-blank lines. `-A` shows tabs as `^I` and line ends as `$`, which is how you find trailing whitespace and Windows line endings.

### nl

```bash
nl -ba -w2 -s' | ' app.conf
```

```text
 1 | # application settings
 2 | listen = 127.0.0.1:8080
 3 | workers = 4
 4 | loglevel = info
 5 | timeout = 30
```

Line by line: `-ba` numbers all lines, `-w2` sets the number width, `-s` sets the separator. `nl` is for humans reading a reference; `cat -n` is quicker to type.

### tac

```bash
tac users.csv | head -2
```

```text
4,dube,security,true
3,chen,support,false
```

Line by line: reversed order, so the last line of the file is first. Useful when the newest entry is appended at the end and the file is small. On a large log, `tail -n 100` is cheaper.

### less

```bash
less access.log
```

Keys worth knowing: `space` forward a page, `b` back, `/pattern` search forward, `?pattern` search back, `n` next match, `N` previous, `g` top, `G` bottom, `F` follow like `tail -f`, `q` quit. `less +F` starts in follow mode and Ctrl-C returns to navigation.

## Files and configuration

| Variable | Effect |
|---|---|
| `LESS` | Default options, for example `-R` for colour, `-S` to chop long lines |
| `PAGER` | Program used by other tools that page output |
| `LESSHISTFILE` | Where `less` keeps its search history; set to `/dev/null` to disable |

## Guided walkthrough

1. Read a small file whole.

   ```bash
   cat ~/lab/text/users.csv
   ```

2. Number the same file.

   ```bash
   cat -n ~/lab/text/users.csv
   ```

3. Read it backwards, two lines.

   ```bash
   tac ~/lab/text/users.csv | head -2
   ```

4. Page a log and search inside it.

   ```bash
   less ~/lab/text/access.log
   ```

   Type `/404`, press Enter, then `n` to move between matches. Press `q`.

5. Show invisible characters, which is how you find a stray carriage return.

   ```bash
   cat -A ~/lab/text/app.conf | head -3
   ```

## Common mistakes

### `cat` on a huge file

Cause: habit.

Fix: `less` for reading, `head` or `tail` for the ends, `grep` for a pattern. If output is already scrolling, Ctrl-C stops it.

### `less` leaves the screen blank or shows control characters

Cause: binary content, or colour codes without `-R`.

Fix: `less -R` for colour, and use `file` (lesson 02.06) to check whether it is text at all before paging it.

### `tac` appears to hang

Cause: stdin is a stream that never ends.

Fix: `tac` needs the end of input. For a growing file, use `tail -f`.

## Security notes

- Paging a file you do not own depends on read permission; `less` does not bypass it.
- Terminal escape sequences in a file can alter your terminal when paged; `less -R` is safer than raw output, and `cat -v` reveals control characters.
- Do not pipe secrets into a pager on a shared terminal; the scrollback persists.

## Who uses this

- System administrators: `less` is the default way to read logs and configuration.
- DevOps engineers: `cat -A` finds CRLF and tabs in generated files.
- Network engineers: pagers behave the same on most appliances.
- Security practitioners: control characters in logs can hide content.
- Support staff: asking for "the first 20 lines" gives a precise request.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `less` package | `less` | `less` |
| Default `PAGER` | `less` | `less` |
| `nl` availability | coreutils | coreutils |

## Exercises

**Beginner.** Print the first three lines of `access.log` with line numbers, using two different tools.

**Intermediate.** Find the last two entries in `users.csv` in reverse order, and explain which tool is cheaper for a 1 GB file.

**Challenge.** A file prints correctly in `cat` but shows `^M` at the end of every line in `cat -A`. Explain what that is, where it came from, and how to fix it without corrupting the data.

## Knowledge check

1. What does `cat` do with no arguments?
2. When is `tac` a bad choice?
3. What does `cat -A` reveal?
4. Why does `less` work on files larger than memory?
5. Which key follows a growing file in `less`?

## Summary and further reading

`cat` copies, `less` pages, `head` and `tail` take the ends, `nl` numbers and `tac` reverses. Match the tool to the size of the file and the question you are asking.

- GNU coreutils `cat`: <https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html>
- `man 1 less` for the full key list

## Navigation

Previous: [Module 02 overview](../02-filesystem-and-files/README.md)
Next: [head, tail and following logs](02-head-tail-and-following-logs.md)
Module: [Module 03 overview](README.md)
