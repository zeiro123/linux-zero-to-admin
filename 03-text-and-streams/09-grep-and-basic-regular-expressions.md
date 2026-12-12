---
title: grep and regular expressions
module: 03
lesson: 09
difficulty: intermediate
time: 30 minutes
prerequisites: [03-08]
---

# grep and regular expressions

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 03.08 |

## What you will be able to do

- Search files and streams with the right options, not the same three every time.
- Write basic and extended regular expressions that match what you intend.
- Use grep's exit status in a condition, which is how scripts depend on it.
- Explain the difference between a glob and a regular expression, in one sentence.

## Why it matters

"Find every failed login from this subnet in the last hour" is a grep with an anchored expression and a file, or a pipeline of them. Done with the wrong quantifier it returns thousands of lines, and a busy engineer concludes the machine is under attack.

Exit status matters more than output in automation: `grep -q` is how a script asks "does this file contain the pattern" without printing anything.

## In plain language

A regular expression is a pattern language for text. `grep` reads a stream and prints lines that contain a match.

It is not the same language the shell uses for filenames: `*` after a character in a regex means "repeat", while in a filename it means "anything".

## Technically

`grep` matches **lines**, not the whole file. Three dialects matter: **BRE** (basic, default), **ERE** (`-E`), and **PCRE** (`-P`, not available in every build). In BRE, `+`, `?`, `|` and `()` are literal unless escaped; in ERE they are operators.

Core syntax: `.` any character, `*` zero or more of the previous, `[abc]` a class, `^` start of line, `$` end of line, `\<` and `\>` word boundaries in GNU grep, `{n,m}` repetition in ERE.

Exit status: 0 for at least one match, 1 for none, 2 for an error. Scripts test the status, not the output.

## Diagram

```mermaid
flowchart LR
    F[Input lines] --> M{Regex match?}
    M -->|yes| O[Printed]
    M -->|no| D[Discarded]
    O --> S[Exit status 0 if any matched]
    D --> S2[1 if none]
```

`grep` filters lines; the status reports whether anything survived.

## Commands

### Counting and locating

```bash
grep -c ' 200 ' access.log
grep -n 'POST' access.log
```

```text
3
2:198.51.100.7 - - [12/Dec/2026:08:02:44 +0200] "POST /login HTTP/1.1" 401 512
6:198.51.100.7 - - [12/Dec/2026:08:06:10 +0200] "POST /login HTTP/1.1" 200 640
```

Line by line: `-c` prints a count, not the lines; the pattern includes spaces so it matches the status field rather than any `200` in a byte count. `-n` prefixes the line number, which is what you quote when discussing a specific line.

### Inverting and extending

```bash
grep -v ' 200 ' access.log | wc -l
grep -E '40[13] ' access.log | wc -l
```

```text
3
2
```

Line by line: `-v` keeps lines that do not match, so this counts non-200 responses. `-E` enables extended syntax, so `40[13]` matches 401 or 403. Without `-E`, the class still works; it is the other operators that need it.

### Anchors and exit status

```bash
grep -c '^203\.' access.log
grep -q '404' access.log; echo "found=$?"
grep -q '500' access.log; echo "notfound=$?"
```

```text
3
found=0
notfound=1
```

Line by line: `^` anchors to the start of the line, and `\.` is a literal dot, so this counts lines from addresses beginning `203.`. `-q` prints nothing and only sets the status; 0 means found, 1 means not found.

## Files and configuration

| Option | Effect |
|---|---|
| `-r` | Recurse into directories |
| `-l` | Print only filenames with matches |
| `-i` | Case-insensitive |
| `-w` | Match whole words |
| `-A n`, `-B n`, `-C n` | Context lines after, before, both |
| `--color=auto` | Highlight matches on a terminal |

## Guided walkthrough

1. Count successful responses.

   ```bash
   grep -c ' 200 ' ~/lab/text/access.log
   ```

2. Show the failures with context.

   ```bash
   grep -B1 -A1 -E ' 40[13] ' ~/lab/text/access.log
   ```

3. Search recursively for a setting.

   ```bash
   grep -rn 'loglevel' ~/lab/text
   ```

4. Use the status in a condition.

   ```bash
   if grep -q ' 500 ' ~/lab/text/access.log; then echo "server errors"; else echo "no server errors"; fi
   ```

5. Show BRE versus ERE.

   ```bash
   echo 'abbb' | grep 'ab\+'; echo 'abbb' | grep -E 'ab+'
   ```

## Common mistakes

### `grep: Invalid regular expression`

Cause: unbalanced brackets or a PCRE-only construct under BRE.

Fix: check the expression, and use `-E` for extended syntax or `-F` for fixed strings.

### Counting the wrong thing

Cause: an unanchored pattern matching inside other fields.

Fix: anchor with `^` and `$`, include the surrounding characters, and test the count against a sample.

### `grep` returns 2 in a script condition

Cause: the file does not exist; 2 is an error, not "no match".

Fix: test for the file first, and treat 2 differently from 1.

### Confusing glob and regex

Cause: `*` means "anything" in a filename and "repeat" in a regex.

Fix: `grep '.*'` matches any line; `grep '*'` is a common mistake that matches lines containing a literal asterisk in BRE.

## Security notes

- `grep` reads files you can read; it does not bypass permissions.
- Searching a large tree with `-r` can be slow and can cross into mounted filesystems; use `--exclude-dir` and `-I` to skip binaries.
- Logs may contain credentials in query strings; redact before sharing output.

## Who uses this

- System administrators: the first filter in almost every investigation.
- DevOps engineers: `grep -q` in CI checks and scripts.
- Network engineers: searching configuration dumps.
- Security practitioners: signature-style matching and log triage.
- Support staff: finding the one line a user reported.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `grep` implementation | GNU grep | GNU grep |
| PCRE support | `-P` available | `-P` available |
| Recursive symlink default | follows with `-r`, not with `-R` | same |

## Exercises

**Beginner.** Count the 404 responses and print the matching line with its line number.

**Intermediate.** Write an extended expression that matches either 401 or 403 but not 404, and prove it against the log.

**Challenge.** A script must fail if a configuration file contains `PermitRootLogin yes` on an uncommented line. Write the test with `grep`, including the anchors, and explain what each part prevents.

## Knowledge check

1. What does `grep` match, lines or files?
2. What are the three exit statuses, and what does each mean?
3. When is `-E` needed?
4. What does `-q` change?
5. Why does `^` matter in a configuration check?

## Summary and further reading

`grep` filters lines and reports whether anything matched. Learn BRE versus ERE, anchor your patterns, and test the exit status rather than the output. For structured data, `awk` (next lesson) is usually the better tool.

- GNU grep manual: <https://www.gnu.org/software/grep/manual/grep.html>
- POSIX regular expressions: <https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap09.html>

## Navigation

Previous: [tee and xargs](08-tee-and-xargs.md)
Next: [sed](10-sed-stream-editing.md)
Module: [Module 03 overview](README.md)
