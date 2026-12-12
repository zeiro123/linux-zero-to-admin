---
title: ls, cd and pwd
module: 02
lesson: 04
difficulty: beginner
time: 25 minutes
prerequisites: [02-03]
---

# ls, cd and pwd

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 02.03 |

## What you will be able to do

- Read every column of a long listing, including link count and inode.
- Choose the right `ls` options instead of reaching for the same three every time.
- Count files, sort by time or size, and list directories without their contents.
- Explain what `.` and `..` are in a listing.

## Why it matters

A disk fills with files nobody remembers creating; the newest are the suspects. A service cannot read a file that is "definitely there"; the group column answers it. A directory has a strange name; `ls -b` shows the control characters.

Almost every investigation begins with a listing, and the options decide whether the listing answers the question.

## In plain language

`ls` lists what is in a place. `cd` moves you. `pwd` tells you where you are.

The trick is that `ls` has about sixty options, and three of them answer most questions once you know which three.

## Technically

A long listing (`ls -l`) shows: type and permissions, hard link count, owner, group, size in bytes, modification time, name. With `-i` it adds the inode number. With `-h` sizes become human-readable.

Sorting is by name unless asked otherwise: `-t` by modification time newest first, `-S` by size largest first, `-r` reverses. `-d` lists a directory itself rather than its contents, which is how you see a directory's own permissions. `-a` includes dotfiles; `-A` includes them but not `.` and `..`.

A subtlety worth knowing: `ls` shows the modification time of the file itself, but for a directory that is the time an entry was added, removed or renamed inside it, not the time a file's contents changed.

## Diagram

```mermaid
flowchart LR
    L["-rw-r-----  2  student student  29  Dec 12 20:21  report.txt"]
    L --> T[Type and mode]
    L --> N[Link count]
    L --> O[Owner and group]
    L --> S[Size in bytes]
    L --> M[Modification time]
    L --> F[Name]
```

Six fields and a name. The second field is the one people misread: it is how many names point at the inode.

## Commands

### ls -l

```bash
ls -l docs
```

```text
total 12
-rw-r--r-- 1 student student  6 Jan 15  2026 notes.md
-rw-r----- 2 student student 29 Dec 12 20:21 report-hard.txt
-rw-r----- 2 student student 29 Dec 12 20:21 report.txt
```

Line by line: `total 12` is disk blocks used by these entries, in 1K units here, not the sum of the sizes. `-rw-r--r--` is a regular file, owner read and write, group read, others read. `1` and `2` are link counts: `notes.md` has one name, the report files have two, which is the hard link taught in 02.08. `6` and `29` are byte sizes. A date with no time (`Jan 15  2026`) means the file is more than six months old.

### ls -la

```bash
ls -la | head -6
```

```text
total 28
drwxr-xr-x 7 student student 4096 Dec 12 20:22 .
drwxr-xr-x 3 student student 4096 Dec 12 20:21 ..
drwxr-xr-x 2 student student 4096 Dec 12 20:21 docs
drwxr-xr-x 2 student student 4096 Dec 12 20:21 images
drwxr-xr-x 2 student student 4096 Dec 12 20:21 old
```

Line by line: `.` is the directory itself, `..` its parent, both real entries with inodes and link counts. The link count of a directory is 2 plus the number of subdirectories, because each subdirectory's `..` points back.

### ls -lt and ls -lS

```bash
ls -lt docs
```

```text
total 12
-rw-r----- 2 student student 29 Dec 12 20:21 report.txt
-rw-r----- 2 student student 29 Dec 12 20:21 report-hard.txt
-rw-r--r-- 1 student student  6 Jan 15  2026 notes.md
```

Newest first. `-lS` sorts by size instead, and `-ltr` gives oldest first, which is useful when reading logs by hand.

### ls -d and ls -i

```bash
ls -d */
```

```text
docs/
images/
old/
shared/
work/
```

`-d` lists directories themselves, with a trailing slash because of the shell's completion style in the alias or `-F`; it is the way to see a directory's permissions and owner. `-i` prints the inode number, which is how you prove two names are the same file.

## Files and configuration

| Setting | Effect |
|---|---|
| `LS_COLORS` | Colours by file type |
| `ls --color=auto` | Colour only on a terminal |
| `alias ls='ls --color=auto'` | Common in `~/.bashrc` |
| `LC_COLLATE` | Sort order of names |

## Guided walkthrough

1. Read a long listing and identify the link count.

   ```bash
   ls -l ~/lab/fs/docs
   ```

2. Include hidden entries and explain `.` and `..`.

   ```bash
   ls -la ~/lab/fs | head -5
   ```

3. Sort by time and by size.

   ```bash
   ls -lt ~/lab/fs/docs
   ls -lS ~/lab/fs
   ```

4. List directories without their contents.

   ```bash
   ls -d ~/lab/fs/*/
   ```

5. Show inode numbers.

   ```bash
   ls -li ~/lab/fs/docs
   ```

6. Move somewhere and confirm with `pwd`.

   ```bash
   cd ~/lab/fs/docs && pwd
   ```

## Common mistakes

### `ls` shows nothing in a directory you know has files

Cause: the files are hidden (dotfiles), or you are in a different directory than you think.

Fix: `ls -A` and `pwd`.

### `ls -R` on a large tree hangs

Cause: recursion plus slow storage or network filesystems.

Fix: `find` is better for recursive work and shows paths; use `ls` for one level.

### Colours in a redirected listing

Cause: `--color=always` in an alias.

Fix: `--color=auto` or `--color=never`; colours in a file are escape sequences.

### Confusing `ls -l` size with disk usage

Cause: sparse files and block allocation.

Fix: `du` reports allocated blocks, `ls -l` reports apparent size; they differ for sparse files and for directories.

## Security notes

- A file you cannot read still appears in a listing if the directory is readable; the directory permission decides.
- `ls` does not show extended attributes, ACLs or capabilities; use `getfacl`, `getfattr` and `getcap`.
- Coloured output can be spoofed by a malicious `LS_COLORS`; do not source environment files you did not write.

## Who uses this

- System administrators: first command in any "what is in here" question.
- DevOps engineers: listing a container filesystem to see what the image actually shipped.
- Network engineers: same habits on appliances with a trimmed `ls`.
- Security practitioners: permissions and unusual names are visible in a long listing.
- Support staff: asking for `ls -l` output is a precise request a user can follow.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default alias | `ls --color=auto` in `~/.bashrc` | alias in `/etc/profile.d/` |
| `ls` implementation | uutils on Ubuntu 26.04 images | GNU coreutils |
| `-h` support | Yes | Yes |

## Exercises

**Beginner.** Produce a long listing of your home directory and explain every field of one line.

**Intermediate.** Find the five largest files in `/var/log` using `ls` and one other command, and explain why `ls` alone is a poor tool for that.

**Challenge.** A file's link count is 3. Explain what that means, how you would find the other names, and why deleting one name does not free the data.

## Knowledge check

1. What are the six fields of a long listing before the name?
2. What does the link count mean for a file, and for a directory?
3. When does `ls -l` show a year instead of a time?
4. What does `-d` change?
5. Why can `ls -l` size differ from `du`?

## Summary and further reading

`ls -l` answers permissions, ownership, size and age; `-a` shows hidden entries; `-t`, `-S` and `-r` reorder; `-d` stops at the directory; `-i` reveals identity. `cd` and `pwd` keep you oriented.

- GNU coreutils `ls`: <https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html>
- `man 1 ls` on your system, and check `man -w ls` (lesson 01.09)

## Navigation

Previous: [Absolute and relative paths](03-absolute-and-relative-paths.md)
Next: [mkdir, touch, cp, mv and rm](05-mkdir-touch-cp-mv-rm.md)
Module: [Module 02 overview](README.md)
