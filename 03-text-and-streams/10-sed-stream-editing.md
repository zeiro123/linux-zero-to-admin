---
title: sed
module: 03
lesson: 10
difficulty: intermediate
time: 30 minutes
prerequisites: [03-09]
---

# sed

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 03.09 |

## What you will be able to do

- Substituting text on selected lines, and delete or print lines by address.
- Edit a file in place and explain what makes that risky.
- Capture groups and reorder fields.
- Decide when `sed` is the wrong tool and `awk` is the right one.

## Why it matters

Configuration changes are the most common bulk edit in administration: change one setting in a hundred files, comment out a directive, replace a hostname. `sed` does it in one line and, with `-i`, does it in place.

`-i` is also how people destroy configuration. An expression that matches more than intended, run with a backup suffix forgotten, leaves nothing to compare against.

## In plain language

`sed` is a line-by-line editor that does not show you an interface. You give it a script: on lines matching this, do that.

It is a filter: read a line, apply the script, print the result.

## Technically

`sed` reads input line by line, applies commands to each, and prints the pattern space unless told otherwise. Addresses select lines: `5`, `2,4`, `/pattern/`, `$`, or `first~step`.

The substitution command is `s/regex/replacement/flags`, where flags include `g` for all occurrences on a line, `i` for case-insensitive, and `p` to print. `-n` suppresses automatic printing, which is why `sed -n '2,3p'` shows only those lines. `-i` edits in place; `-i.bak` keeps a backup with that suffix.

Capture groups use `\(...\)` in BRE or `(...)` with `-E`, and are referenced as `\1`.

## Diagram

```mermaid
flowchart LR
    L[Line in] --> A{Address matches?}
    A -->|no| P[Printed unchanged]
    A -->|yes| C[Command: s, d, p, y]
    C --> P2[Result printed]
    P --> N[Next line]
    P2 --> N
```

An address decides whether the command runs; the command decides what the line becomes.

## Commands

### Printing selected lines

```bash
sed -n '2,3p' users.csv
```

```text
1,adams,sysadmin,true
2,bello,dev,true
```

Line by line: `-n` suppresses automatic output, `2,3p` prints lines two to three. Without `-n`, the file would be printed twice: once by the command, once by the default.

### Substituting

```bash
sed 's/,/ /g' users.csv | head -2
```

```text
id name role active
1 adams sysadmin true
```

Line by line: replace every comma with a space, on every line, because of `g`. Without `g`, only the first comma per line would change.

### Deleting

```bash
sed '/^#/d' app.conf
```

```text
listen = 127.0.0.1:8080
workers = 4
loglevel = info
timeout = 30
```

Line by line: delete lines beginning with `#`, which removes comments and leaves settings. The file is unchanged; the output is the filtered version.

### Capture groups

```bash
echo '2026-12-12' | sed -E 's/([0-9]{4})-([0-9]{2})-([0-9]{2})/\3\/\2\/\1/'
```

```text
12/12/2026
```

Line by line: three groups are captured and printed in reverse order with slashes, which need escaping because `/` is the delimiter. Choosing a different delimiter (`s#...#...#`) avoids most escaping.

## Files and configuration

| Option | Effect |
|---|---|
| `-n` | Suppress default printing |
| `-i[SUFFIX]` | Edit in place, optionally keeping a backup |
| `-E` or `-r` | Extended regular expressions |
| `-e` | Multiple expressions |
| `-f file` | Read the script from a file |

## Guided walkthrough

1. Preview a change without writing it.

   ```bash
   sed 's/workers = 4/workers = 8/' ~/lab/text/app.conf | grep workers
   ```

2. Make the change with a backup.

   ```bash
   cp ~/lab/text/app.conf /tmp/app.conf.orig
   sed -i.bak 's/workers = 4/workers = 8/' ~/lab/text/app.conf
   diff /tmp/app.conf.orig ~/lab/text/app.conf
   ```

3. Comment out a line by address pattern.

   ```bash
   sed -i.bak2 '/^timeout/ s/^/# /' ~/lab/text/app.conf; grep timeout ~/lab/text/app.conf
   ```

4. Reorder date fields.

   ```bash
   echo '12/12/2026' | sed -E 's#([0-9]{2})/([0-9]{2})/([0-9]{4})#\3-\2-\1#'
   ```

5. Show selective printing with addresses.

   ```bash
   sed -n '/adams/p' ~/lab/text/users.csv
   ```

## Common mistakes

### `sed: -e expression #1, char 0: no previous regular expression`

Cause: a script with an empty address or a missing command.

Fix: check quoting; an empty variable in the middle of an expression is the usual cause.

### `-i` changed more than intended

Cause: an unanchored pattern matched other lines.

Fix: always run without `-i` first and diff; use `-i.bak` so the original exists.

### `-i` behaves differently on macOS

Cause: BSD `sed` requires an argument to `-i`.

Fix: `sed -i ''` on BSD; GNU accepts `-i` alone. This is a portability trap in shared scripts.

### Slashes need escaping

Cause: `/` is the delimiter.

Fix: use another delimiter, such as `s|a|b|g` or `s#a#b#g`.

## Security notes

- `sed -i` rewrites the file, which changes inode, ownership and possibly permissions; check with `stat` before and after on privileged files.
- Editing configuration of a running service does not apply it; reload deliberately and verify.
- An expression built from untrusted input can be used for injection; never interpolate user data into a sed script without validation.

## Who uses this

- System administrators: bulk configuration edits with backups.
- DevOps engineers: templating and normalisation in build steps.
- Network engineers: rewriting exported device configurations.
- Security practitioners: scrubbing sensitive fields before sharing logs.
- Support staff: correcting a single setting across many files.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| GNU sed | Default | Default |
| `-i` without suffix | Accepted | Accepted |
| POSIX character classes | Yes | Yes |

## Exercises

**Beginner.** Print lines two and four of `users.csv` with `sed -n`.

**Intermediate.** Remove all comment lines from `app.conf` and change every `=` to a colon followed by a space, in one pipeline.

**Challenge.** Write a `sed` command that swaps the second and third comma-separated fields of every line except the header, and explain why a backup is mandatory.

## Knowledge check

1. Why does `sed -n '2p'` print one line while `sed '2p'` prints three?
2. What does the `g` flag change?
3. What does `-i.bak` do?
4. How do capture groups work in `-E` mode?
5. Why is a different delimiter useful?

## Summary and further reading

`sed` applies commands to addressed lines: substitute, delete, print, reorder. Preview without `-i`, diff the result, keep a backup. For field arithmetic and aggregation, use `awk`.

- GNU sed manual: <https://www.gnu.org/software/sed/manual/sed.html>
- POSIX sed: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/sed.html>

## Navigation

Previous: [grep and regular expressions](09-grep-and-basic-regular-expressions.md)
Next: [awk](11-awk-field-processing.md)
Module: [Module 03 overview](README.md)
