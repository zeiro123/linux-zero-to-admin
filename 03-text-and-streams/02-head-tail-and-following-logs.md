---
title: head, tail and following logs
module: 03
lesson: 02
difficulty: beginner
time: 20 minutes
prerequisites: [03-01]
---

# head, tail and following logs

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 03.01 |

## What you will be able to do

- Read the first or last N lines, or bytes, of a file.
- Follow a log while it is written, and survive log rotation.
- Explain the difference between `-f` and `-F`, and when the difference matters.
- Watch several files at once during an incident.

## Why it matters

"Watch the log while I retry" is the most common request in a joint debugging session. `tail -f` answers it, and `tail -F` keeps answering it after the log rotates at midnight. Choosing the wrong one means the output silently stops and everyone concludes the problem stopped happening.

`head` answers the opposite question: what does this file start with, which is how you check a CSV header before importing it.

## In plain language

`head` reads from the top: useful for headers and the first few records. `tail` reads from the bottom: useful for the newest entries.

`-f` means "do not exit, keep showing new lines as they arrive". `-F` means the same, but follows the name rather than the open file, so it keeps working after rotation.

## Technically

Both tools work on lines by default and on bytes with `-c`. `head -n -5` prints everything except the last five lines; `tail -n +5` starts at line five. Both accept multiple files and print a header for each.

Following works by seeking to the end of the file and polling for growth. With `-f`, the tool holds the file open; when log rotation renames and recreates it, the open descriptor points at the old file and output stops. `-F` re-opens by name and also retries if the file is temporarily missing, which is why it is the correct choice for production logs.

## Diagram

```mermaid
flowchart LR
    W[Writer appends] --> F1[access.log]
    F1 -->|tail -f holds the inode| T1[Output stops after rotation]
    F1 --> R[Rotated to access.log.1]
    N[New access.log] -->|tail -F follows the name| T2[Output continues]
```

The difference is the inode versus the name.

## Commands

### head and tail

```bash
head -2 access.log
tail -2 access.log
```

`head -2`:

```text
203.0.113.10 - - [12/Dec/2026:08:01:11 +0200] "GET /index.html HTTP/1.1" 200 1043
198.51.100.7 - - [12/Dec/2026:08:02:44 +0200] "POST /login HTTP/1.1" 401 512
```

`tail -2`:

```text
203.0.113.10 - - [12/Dec/2026:08:05:55 +0200] "GET /missing HTTP/1.1" 404 153
198.51.100.7 - - [12/Dec/2026:08:06:10 +0200] "POST /login HTTP/1.1" 200 640
```

Line by line: the first block is the two oldest entries; the second is the two newest. `-n` defaults to 10, so plain `head` and `tail` each show ten lines.

### Following

```bash
tail -f /var/log/syslog
tail -F /var/log/syslog
tail -f /var/log/syslog /var/log/auth.log
```

The multiple-file form prints a `==> file <==` header when the output switches between files, which is how you follow two logs at once.

### Byte and offset forms

```bash
head -c 200 access.log
tail -c 200 access.log
tail -n +3 users.csv
head -n -2 users.csv
```

Line by line: `-c` counts bytes, useful for binary formats and for sampling a huge file. `tail -n +3` starts at line 3, which is how you skip a CSV header. `head -n -2` prints all but the last two lines, supported by GNU coreutils.

## Files and configuration

| Path | Purpose |
|---|---|
| `/var/log/syslog`, `/var/log/messages` | System logs |
| `/var/log/auth.log`, `/var/log/secure` | Authentication |
| `/etc/logrotate.conf`, `/etc/logrotate.d/` | Rotation policy |

## Guided walkthrough

1. Check a CSV header before importing.

   ```bash
   head -1 ~/lab/text/users.csv
   ```

2. Read the newest two entries.

   ```bash
   tail -2 ~/lab/text/access.log
   ```

3. Skip the header and read the data.

   ```bash
   tail -n +2 ~/lab/text/users.csv
   ```

4. Follow a file you append to yourself. Run the first command, then in another terminal append a line.

   ```bash
   tail -f ~/lab/text/access.log
   echo '192.0.2.9 - - [12/Dec/2026:09:00:00 +0200] "GET /new HTTP/1.1" 200 10' >> ~/lab/text/access.log
   ```

5. Follow two logs at once, and press Ctrl-C to stop.

   ```bash
   tail -f /var/log/syslog /var/log/auth.log 2>/dev/null
   ```

## Common mistakes

### `tail -f` stops producing output at midnight

Cause: log rotation replaced the file.

Fix: `tail -F`, which reopens by name.

### `head` on a compressed log

Cause: `.gz` files are binary.

Fix: `zcat file.gz | head` or `zless file.gz`.

### `tail -n +0`

Cause: line numbering starts at 1.

Fix: `tail -n +1` means the whole file, which is what `cat` would do.

## Security notes

- Log files can contain personal data and credentials in URLs; treat captures before sharing them.
- Following a log does not require root if the file is readable; do not grant broader read access just to watch a log.
- A log that grows faster than you can read can defeat `tail`; use rate-limited views or a log system.

## Who uses this

- System administrators: the first tool in any joint debugging session.
- DevOps engineers: CI logs are read the same way, with `-F` for pipelines that rotate.
- Network engineers: appliance logs often rotate on size rather than time.
- Security practitioners: following authentication logs during an attack.
- Support staff: "send me the last 50 lines" is a precise and safe request.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| System log | `/var/log/syslog` | `/var/log/messages` |
| Authentication | `/var/log/auth.log` | `/var/log/secure` |
| Rotation | logrotate | logrotate |

## Exercises

**Beginner.** Print the header and the last two records of `users.csv` in two commands.

**Intermediate.** Follow `access.log`, append a line from a second terminal, and prove the output appeared without restarting the command.

**Challenge.** Write the smallest command that shows only the third line of a ten-line file, and explain why `head -3 | tail -1` is a common alternative.

## Knowledge check

1. What does `-n` default to?
2. What is the difference between `-f` and `-F`?
3. How do you skip the first line of a CSV?
4. What does `-c` change?
5. Why does `tail -f` stop after rotation?

## Summary and further reading

`head` and `tail` answer "first" and "last" cheaply; `-F` survives rotation and belongs in production habits. Byte offsets and `+N` forms cover the cases lines cannot.

- GNU coreutils `head` and `tail`: <https://www.gnu.org/software/coreutils/manual/html_node/head-invocation.html>
- `man 1 tail` for the retry and rotation options

## Navigation

Previous: [cat, tac, nl and less](01-cat-tac-nl-and-less.md)
Next: [echo, printf and escaping](03-echo-printf-and-escaping.md)
Module: [Module 03 overview](README.md)
