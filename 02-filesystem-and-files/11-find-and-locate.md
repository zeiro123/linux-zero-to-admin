---
title: find and locate
module: 02
lesson: 11
difficulty: intermediate
time: 30 minutes
prerequisites: [02-10]
---

# find and locate

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 02.10 |

## What you will be able to do

- Search by name, type, size, time, owner, permission and inode.
- Act on results safely with `-print` first, then `-exec` or `-delete`.
- Explain why `locate` is faster and why it can be wrong.
- Build a search that cannot escape the tree you intended.

## Why it matters

An auditor asks for every world-writable file outside `/tmp`. A capacity question needs files larger than 1 GB modified this week. A security review needs setuid binaries owned by root. Each is one `find` expression, and doing them by hand takes hours.

`find` is also the tool that deletes things. The difference between `-print` and `-delete` is one word and a career.

## In plain language

`find` walks a tree and tests each file against your conditions. `locate` looks in an index and answers instantly, but the index may be old.

Think of `find` as searching every shelf, and `locate` as asking the librarian who last updated the catalogue.

## Technically

`find <path> <expression>` evaluates an expression left to right with implicit `-and`. Predicates test metadata; actions do something. Common predicates:

| Predicate | Tests |
|---|---|
| `-name`, `-iname` | Name, case-sensitively or not |
| `-path`, `-ipath` | Whole path with globs |
| `-type f\|d\|l` | Regular file, directory, symlink |
| `-size +100M` | Size, with `c`, `k`, `M`, `G` suffixes |
| `-mtime -7`, `-mmin -60` | Modified within days or minutes |
| `-newermt '2026-01-01'` | Modified after a date |
| `-user`, `-group`, `-uid` | Ownership |
| `-perm -4000` | At least these permission bits |
| `-inum` | Inode number |
| `-links +1` | Link count |
| `-xdev` | Do not cross filesystems |
| `-maxdepth`, `-mindepth` | Depth limits |
| `-empty` | Empty file or directory |

Actions: `-print` (default), `-printf`, `-exec cmd {} +`, `-exec cmd {} \;`, `-delete`, `-ls`.

`-exec ... +` passes many paths at once, which is faster; `\;` runs once per file. `-delete` implies `-depth` and is irreversible.

`locate` searches a database built by `updatedb`, usually nightly. It can return files that no longer exist and miss files created since the last rebuild.

## Diagram

```mermaid
flowchart TD
    S[find starts at path] --> W[Walk entries]
    W --> T{Expression true?}
    T -->|No| W
    T -->|Yes| A[Action: print, exec, delete]
    A --> W
    L[locate pattern] --> Q[Query updatedb database]
    Q --> R[Results, possibly stale]
```

`find` reads the filesystem; `locate` reads an index.

## Commands

### find by name and type

```bash
cd ~/lab/fs
find . -type f -name '*.txt'
```

```text
./docs/report.txt
./docs/report-hard.txt
```

Line by line: `-type f` excludes directories with matching names; `-name` matches the basename only. `-path './docs/*'` would match on the whole path.

### find by time

```bash
find . -newermt '2026-12-12 20:00' -type f
```

```text
./docs/report.txt
./docs/notes.md
./docs/report-hard.txt
```

Line by line: `-newermt` compares modification time with a parsed date, which is easier to reason about than `-mtime` day counts. Order matters: put the cheap tests first.

### find and act

```bash
find docs -name '*.txt' -exec wc -l {} +
```

```text
  2 docs/report.txt
  2 docs/report-hard.txt
  4 total
```

Line by line: `{}` is replaced by the paths, `+` batches them into one invocation, and `wc` prints the total. With `\;` you would get one invocation per file and no total.

### locate

```bash
locate -b '\report.txt'
```

`locate` is not installed on every system; on Ubuntu it is in the `plocate` package, and the database is refreshed by `sudo updatedb`. On the lab system `command -v locate` reported it absent, which is the honest answer rather than a failure.

## Files and configuration

| Path | Purpose |
|---|---|
| `/var/lib/mlocate/mlocate.db` or `/var/lib/plocate/plocate.db` | The index |
| `/etc/updatedb.conf` | Which paths to prune, which filesystems to skip |
| `/etc/cron.daily/plocate` or a systemd timer | When the index is rebuilt |

## Guided walkthrough

1. Find files by name, then confirm the count.

   ```bash
   find ~/lab/fs -name '*.txt' | wc -l
   ```

2. Find by size and time.

   ```bash
   find ~/lab/fs -type f -size +1k
   find ~/lab/fs -type f -mmin -60
   ```

3. Find setuid binaries on the system, read-only.

   ```bash
   find /usr -xdev -perm -4000 -type f 2>/dev/null | head -5
   ```

4. Dry-run a deletion.

   ```bash
   find ~/lab/fs -name '*.tmp' -print
   ```

5. Act on the same expression only after reviewing the list.

   ```bash
   find ~/lab/fs -name '*.tmp' -exec rm -v {} +
   ```

## Common mistakes

### `find: paths must precede expression`

Cause: the path came after the expression, or a glob was expanded by the shell.

Fix: quote globs that belong to `find`: `find . -name '*.txt'`.

### `-delete` removed more than expected

Cause: it acts on every match, including directories with `-depth`.

Fix: always run the same expression with `-print` first, and add `-type f` or `-maxdepth`.

### `find /` takes minutes and crosses network mounts

Cause: no filesystem boundary.

Fix: `-xdev` to stay on one filesystem, and start from the narrowest path that answers the question.

### `locate` returns files that do not exist

Cause: stale index.

Fix: rebuild with `sudo updatedb`, or use `find` when accuracy matters more than speed.

## Security notes

- `find` with `-exec` runs a command per match; a filename can contain shell metacharacters. With `-exec ... +` the paths are arguments, not shell words, which is safer than piping to `xargs` without `-0`.
- `-perm -4000` is the standard audit for setuid binaries; pair it with `-user root`.
- Searching `/proc` or `/sys` with `find` is slow and meaningless; exclude them.
- Deletion found by a pattern is the most common way administrators destroy data they meant to keep.

## Who uses this

- System administrators: audits, cleanups, capacity questions.
- DevOps engineers: artefact discovery and cleanup in build directories.
- Network engineers: configuration search on appliances with a trimmed `find`.
- Security practitioners: permission audits, recent-change searches, integrity checks.
- Support staff: "find the file the user means" across a home directory.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `locate` package | `plocate` | `plocate` |
| Index location | `/var/lib/plocate/plocate.db` | `/var/lib/plocate/plocate.db` |
| `updatedb` timer | `plocate-updatedb.timer` | `plocate-updatedb.timer` |

## Exercises

**Beginner.** Find every `.txt` file under your home directory and count them.

**Intermediate.** Find files larger than 10 MB modified in the last day, then write the same search with `-newermt`.

**Challenge.** Write a one-line audit that lists world-writable files outside `/tmp`, excluding symlinks and other filesystems, and explain why each exclusion is there.

## Knowledge check

1. What is the difference between `-name` and `-path`?
2. Why is `-newermt` easier to use than `-mtime`?
3. What does `-exec ... +` do differently from `-exec ... \;`?
4. Why can `locate` return files that no longer exist?
5. Why run the expression with `-print` before `-delete`?

## Summary and further reading

`find` walks and tests; `locate` queries an index. Learn five predicates, use `-print` before any action, quote your globs and constrain the search with `-xdev` and depth limits.

- GNU findutils manual: <https://www.gnu.org/software/findutils/manual/find.html>
- `man 1 find`, `man 1 locate`, `man 5 updatedb.conf`

## Navigation

Previous: [Inodes and how files are stored](10-inodes-and-how-files-are-stored.md)
Next: [which, whereis and type](12-which-whereis-and-type.md)
Module: [Module 02 overview](README.md)
