---
title: awk
module: 03
lesson: 11
difficulty: intermediate
time: 30 minutes
prerequisites: [03-10]
---

# awk

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 03.10 |

## What you will be able to do

- Select fields, filter records and compute totals with one program.
- Use `NR`, `NF`, `FS` and `OFS` correctly.
- Format output with `printf` inside `awk`.
- Decide between `cut`, `sed` and `awk` for a given job.

## Why it matters

A log has no columns, only spaces; a CSV has commas inside quoted fields; a report needs the sum of a numeric column. `cut` handles the first badly and the second not at all; `awk` handles all three, and its output is stable enough for scripts.

It is also the tool that turns a raw log into the table a manager will actually read.

## In plain language

`awk` reads a file as records (usually lines) and fields (usually words). You tell it what to do with each record.

It is a small programming language with variables, conditions and loops, but most useful programs are one line long.

## Technically

`awk` splits each record by `FS` (default: whitespace runs) into `$1`, `$2`, and so on; `$0` is the whole record. `NR` is the record number across all input, `FNR` within the current file, `NF` the number of fields, `OFS` the output separator.

A program is a list of `pattern { action }` pairs. `BEGIN` runs before input, `END` after. Variables are created on first use and are numeric or string as needed. `-F` sets the field separator; `-v` passes a variable.

## Diagram

```mermaid
flowchart LR
    R[Record] --> S[Split by FS]
    S --> F1[$1 .. $NF]
    F1 --> A{Pattern matches?}
    A -->|yes| C[Action: print, sum, format]
    A -->|no| N[Next record]
    C --> N
```

Split, test, act, repeat; `END` runs once at the finish.

## Commands

### Selecting fields

```bash
awk -F, '{print $2, $3}' users.csv
```

```text
name role
adams sysadmin
bello dev
chen support
dube security
```

Line by line: `-F,` sets the separator to a comma, `$2` and `$3` are name and role, and the comma in `print` separates output with `OFS`, a space by default. The header row was printed too; the next example filters.

### Filtering

```bash
awk -F, '$4 == "true" {print $2}' users.csv
```

```text
adams
bello
dube
```

Line by line: the pattern `$4 == "true"` runs the action only for active users, and the header is skipped because `true` is not the fourth field of the header row.

### Summing

```bash
awk '{sum += $10} END {print "bytes=" sum, "requests=" NR}' access.log
```

```text
bytes=4845 requests=6
```

Line by line: `sum += $10` accumulates the byte count field, uninitialised variables count as 0, and `END` prints once. `NR` is the number of records read, which is the request count.

### Formatting

```bash
awk -F, 'NR > 1 {printf "%-8s %s\n", $2, $3}' users.csv
```

```text
adams    sysadmin
bello    dev
chen     support
dube     security
```

Line by line: `NR > 1` skips the header, `%-8s` left-aligns in eight characters, and `printf` needs an explicit `\n` to end each line.

## Files and configuration

| Variable | Meaning |
|---|---|
| `FS` | Input field separator |
| `OFS` | Output field separator |
| `NR` | Record number across all files |
| `FNR` | Record number within the current file |
| `NF` | Number of fields in the current record |

`awk` implementations: `gawk` (GNU, default on RHEL), `mawk` (default on Debian and Ubuntu), `busybox awk`. `gawk` adds `gensub`, `FPAT` and `--csv`; portable scripts avoid those.

## Guided walkthrough

1. Print the first and last field of each record.

   ```bash
   awk '{print $1, $NF}' ~/lab/text/access.log
   ```

2. Count records containing a pattern.

   ```bash
   awk '/POST/ {count++} END {print count}' ~/lab/text/access.log
   ```

3. Sum a column and format the result.

   ```bash
   awk '{bytes += $10} END {printf "%d bytes in %d requests\n", bytes, NR}' ~/lab/text/access.log
   ```

4. Change the output separator.

   ```bash
   awk -F, 'BEGIN {OFS=" | "} {print $1, $3}' ~/lab/text/users.csv | head -3
   ```

5. Skip a header and print a selected column.

   ```bash
   awk -F, 'NR > 1 {print $2}' ~/lab/text/users.csv
   ```

## Common mistakes

### Everything printed on one line

Cause: `print` without arguments prints `$0`; the fields were not separated as expected because `FS` was wrong.

Fix: check `-F`, and use `printf` when the layout matters.

### `awk: cmd. line:1: unexpected newline`

Cause: quoting broke the program, often `$1` expanded by the shell.

Fix: single-quote the program so `$1` reaches `awk`.

### Numeric comparison fails

Cause: a field has trailing spaces or a currency symbol, so it is a string.

Fix: `gsub` the noise first, or use `+0` to coerce: `$3 + 0 > 10`.

### CSV with commas inside quotes

Cause: `-F,` splits inside quoted fields.

Fix: use `gawk --csv` where available, a proper CSV tool, or a real language.

## Security notes

- `awk` can run shell commands through `system()`; never build one from untrusted input.
- Field-based filtering is not validation: a crafted log line can satisfy a pattern.
- Aggregation over logs can expose personal data; treat reports as sensitive.

## Who uses this

- System administrators: reports from logs and CSVs.
- DevOps engineers: parsing build output and metrics.
- Network engineers: parsing `show` command output.
- Security practitioners: counting events by field.
- Support staff: extracting one column from a pasted output.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default `awk` | `mawk` | `gawk` |
| `--csv` support | Not in mawk | gawk 5.2 or later |
| `gensub` | gawk only | gawk only |

## Exercises

**Beginner.** Print the second field of every line in `users.csv` with `awk -F,`.

**Intermediate.** Print only active users and their roles, skipping the header.

**Challenge.** Write a one-line `awk` report of the three status codes in `access.log` with counts and percentages, and explain how you would extend it to bytes per code.

## Knowledge check

1. What is the difference between `$0` and `$1`?
2. What does `-F` change?
3. When does `END` run?
4. What is `NR`?
5. Why does quoting break awk programs so often?

## Summary and further reading

`awk` splits records into fields, tests patterns and acts. It is the right tool for column arithmetic, aggregation and formatted reports, and the wrong tool for structured formats with quoting.

- GNU awk manual: <https://www.gnu.org/software/gawk/manual/>
- POSIX awk: <https://pubs.opengroup.org/onlinepubs/9799919799/utilities/awk.html>

## Navigation

Previous: [sed](10-sed-stream-editing.md)
Next: [cut, sort, uniq, tr, wc and diff](12-cut-sort-uniq-tr-wc-diff.md)
Module: [Module 03 overview](README.md)
