---
title: cut, sort, uniq, tr, wc and diff
module: 03
lesson: 12
difficulty: beginner
time: 30 minutes
prerequisites: [03-11]
---

# cut, sort, uniq, tr, wc and diff

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 03.11 |

## What you will be able to do

- Extract columns by delimiter or character position.
- Sort correctly, including numerically and by key, and explain why `uniq` needs sorted input.
- Count lines, words and bytes, and translate or squeeze characters.
- Compare two files and read the output of `diff` and `comm`.

## Why it matters

Six small tools cover most of the text processing that does not need `awk`: columns, ordering, counting, character classes and comparison. Used together, they turn a raw export into something a spreadsheet or a colleague can use.

The two that cause most confusion are `sort` (because the default is lexical, not numeric) and `uniq` (because it only sees adjacent duplicates).

## In plain language

`cut` takes columns. `sort` puts lines in order. `uniq` collapses repeats. `tr` swaps characters. `wc` counts. `diff` compares.

Each does one thing, so they combine.

## Technically

`cut -d, -f2,4` selects fields by delimiter; `cut -c1-10` selects character positions. `cut` cannot handle fields containing the delimiter, which is why CSV with quoted commas needs something else.

`sort` compares lines lexically by the current collation, so `10` sorts before `9`. `-n` compares numbers, `-k` selects a key, `-t` sets the field separator, `-u` removes duplicates, `-r` reverses.

`uniq` removes adjacent duplicates, so it needs sorted input; `-c` prefixes counts.

`tr` translates or deletes characters; `-s` squeezes repeats. It works on bytes or characters, not on words.

`wc` counts lines, words and bytes; `-l`, `-w`, `-c`, and `-m` for characters.

`diff` reports line differences; `comm` reports lines unique to each file and common to both, given sorted input.

## Diagram

```mermaid
flowchart LR
    C[cut: columns] --> S[sort]
    S --> U[uniq -c]
    U --> R[sort -rn]
    R --> O[Report]
    W[wc] -.-> O
    D[diff/comm] -.-> O
```

Columns, order, counts: the same four-stage shape as the log report in lesson 03.06.

## Commands

### cut

```bash
cut -d, -f2,4 users.csv
```

```text
name,active
adams,true
bello,true
chen,false
dube,true
```

Line by line: `-d,` sets the delimiter, `-f2,4` selects the second and fourth fields, and the output keeps the delimiter between them. Field one was dropped, including the header's `id`.

### sort

```bash
printf '10\n9\n100\n' | sort
printf '10\n9\n100\n' | sort -n
```

```text
10
100
9
9
10
100
```

Line by line: the default is lexical, so `1` sorts before `9`; `-n` compares numeric values. This is the most common sorting mistake in shell reports.

### uniq

```bash
printf 'a\na\nb\n' | uniq -c
```

```text
      2 a
      1 b
```

Line by line: counts adjacent duplicates. Feed it unsorted input and the same value can appear on several lines, each with a smaller count.

### tr, wc, diff, comm

```bash
echo 'a  b   c' | tr -s ' '
wc -l -w -c users.csv
diff v1.txt v2.txt
comm s1.txt s2.txt
```

```text
a b c
  5   5 101 users.csv
2c2
< two
---
> 2
a
		b
	c
```

Line by line: `tr -s` squeezed repeated spaces into one. `wc` reported five lines, five words and 101 bytes. `diff` says line 2 changed: the first file had `two`, the second had `2`. `comm` prints three columns: only in file 1, only in file 2, both; `b` is in both, so it appears in the third column with two tab separators.

## Files and configuration

| Option | Tool | Effect |
|---|---|---|
| `-d`, `-f` | cut | Delimiter and fields |
| `-c` | cut | Character positions |
| `-n`, `-k`, `-t` | sort | Numeric, key, separator |
| `-c` | uniq | Count prefixes |
| `-s` | tr | Squeeze repeats |
| `-u` | diff | Unified format |
| `-y` | diff | Side by side |

## Guided walkthrough

1. Extract two columns from the CSV.

   ```bash
   cut -d, -f1,2 ~/lab/text/users.csv | head -3
   ```

2. Show lexical versus numeric sort.

   ```bash
   printf '9\n10\n100\n' | sort; printf '9\n10\n100\n' | sort -n
   ```

3. Count duplicates correctly.

   ```bash
   awk -F, 'NR>1 {print $3}' ~/lab/text/users.csv | sort | uniq -c
   ```

4. Compare two versions of a configuration.

   ```bash
   diff ~/lab/text/app.conf /tmp/app.conf.orig 2>/dev/null || echo "no backup present"
   ```

5. Use `comm` on two sorted lists.

   ```bash
   printf 'a\nb\n' | sort > /tmp/l1; printf 'b\nc\n' | sort > /tmp/l2; comm /tmp/l1 /tmp/l2
   ```

## Common mistakes

### Sorted output looks wrong

Cause: lexical order.

Fix: `sort -n` for numbers, `sort -k2,2n` for the second field numerically.

### `uniq` leaves duplicates

Cause: input was not sorted.

Fix: `sort | uniq`, or `sort -u` which does both.

### `cut` returns wrong fields on CSV with quotes

Cause: the delimiter appears inside a quoted field.

Fix: use a CSV-aware tool, or `awk` with a proper parser; for simple cases, pre-process.

### `diff` output is hard to read

Cause: default format.

Fix: `diff -u` for unified (the patch format), `diff -y` for side by side.

## Security notes

- Comparing configuration files is a standard audit technique; keep the reference copy under version control, not in `/tmp`.
- `wc -c` reveals size but not content; do not infer absence of data from a count.
- Sorting large files writes temporary files in `/tmp`; set `TMPDIR` for control.

## Who uses this

- System administrators: comparisons and column extraction.
- DevOps engineers: verifying generated files against a reference.
- Network engineers: extracting interface tables from command output.
- Security practitioners: diffing configuration to find unauthorised change.
- Support staff: turning a pasted output into a readable table.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `sort` locale behaviour | Same | Same |
| `comm` availability | coreutils | coreutils |
| `diff` implementation | GNU diffutils | GNU diffutils |

## Exercises

**Beginner.** Extract the name and role columns and count how many roles are unique.

**Intermediate.** Sort `access.log` by the byte field numerically and show the three largest.

**Challenge.** Compare two versions of a file and produce a unified diff that could be applied with `patch`. Explain why the unified format is the one to keep.

## Knowledge check

1. Why does `cut -f` fail on quoted CSV?
2. What is the default sort order, and how do you change it?
3. Why must input be sorted before `uniq`?
4. What do the three columns of `comm` mean?
5. What does `diff -u` produce?

## Summary and further reading

`cut` selects, `sort` orders, `uniq` collapses, `tr` translates, `wc` counts, `diff` compares. Sorting is lexical by default and `uniq` only sees neighbours: those two facts explain most surprises.

- GNU coreutils manual: <https://www.gnu.org/software/coreutils/manual/coreutils.html>
- GNU diffutils: <https://www.gnu.org/software/diffutils/manual/diffutils.html>

## Navigation

Previous: [awk](11-awk-field-processing.md)
Next: [nano](13-nano.md)
Module: [Module 03 overview](README.md)
