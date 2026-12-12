---
title: mkdir, touch, cp, mv and rm
module: 02
lesson: 05
difficulty: beginner
time: 30 minutes
prerequisites: [02-04]
---

# mkdir, touch, cp, mv and rm

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 02.04 |

## What you will be able to do

- Create directory trees in one command and set timestamps deliberately.
- Copy with and without preserving attributes, and know the difference.
- Explain when `mv` renames and when it copies, and why that affects a large move.
- Delete safely, with `rm` guards and a habit of listing first.

## Why it matters

`cp -r` without `-a` loses permissions and timestamps, which breaks a restore. `mv` across filesystems is a copy and a delete, so an interrupted move leaves both halves. `rm -rf` with a typo is the most expensive command in this course.

These five commands appear in every backup script, deployment and cleanup job you will ever write, so the details matter more than the syntax.

## In plain language

Make a folder, make an empty file, copy, move, delete. Four verbs you already know in a file manager.

What the file manager hides is what happens underneath: copying attributes, following links, crossing disks. On the command line those choices are visible, and you have to make them.

## Technically

`mkdir -p` creates missing parents and does not fail if the target exists. `touch` updates access and modification times, or creates an empty file; `-t` and `-d` set a specific time.

`cp` copies contents. Without options it creates a new inode, applies the umask to the new file and sets the current time. `-p` preserves mode, ownership (where permitted) and timestamps; `-a` implies `-p`, recurses and preserves links. `-r` recurses but does not preserve anything.

`mv` is a rename when source and destination are on the same filesystem: the directory entry moves, the inode is unchanged. Across filesystems it is a copy followed by an unlink, so it is slower and can fail halfway.

`rm` removes a name. When the link count reaches zero and no process has the file open, the blocks are freed. There is no recycle bin, and `rm -rf` suppresses the prompts that `-i` would give.

## Diagram

```mermaid
flowchart TD
    C[cp source dest] --> S{Same filesystem?}
    S -->|any| N[New inode, new times unless -p or -a]
    M[mv source dest] --> T{Same filesystem?}
    T -->|Yes| R[Entry renamed, same inode]
    T -->|No| CP[Copy then unlink]
    D[rm name] --> L{Link count zero?}
    L -->|Yes| F[Blocks freed when no process holds it]
    L -->|No| K[Name gone, data remains]
```

The middle branch explains both the speed of a rename and the risk of an interrupted move between disks.

## Commands

### mkdir

```bash
mkdir -p a/b/c && find a -type d
```

```text
a
a/b
a/b/c
```

Line by line: `-p` created the parents; without it the command fails with `No such file or directory`. `find` proves the result. `mkdir -p` is idempotent, which is why scripts use it.

### touch

```bash
touch -t 202601010900 a/b/c/stamp
stat -c '%n %y' a/b/c/stamp
```

```text
a/b/c/stamp 2026-01-01 09:00:00.000000000 +0200
```

Line by line: `-t` takes `[[CC]YY]MMDDhhmm`, so `202601010900` is 1 January 2026, 09:00. `stat -c` prints a custom format, here name and modification time. An empty file created this way is the standard way to seed a log rotation or a cache marker.

### cp

```bash
cp -p docs/notes.md a/
stat -c '%n %a %y' a/notes.md
```

```text
a/notes.md 644 2026-01-15 11:00:00.000000000 +0200
```

Line by line: mode 644 and the original timestamp survived because of `-p`. Without it, the copy would have today's time and the umask-derived mode. `-a` would also preserve ownership where permitted and copy symlinks as links rather than following them.

### mv

```bash
mv a/notes.md a/renamed.md
ls a
```

```text
b
renamed.md
```

Line by line: a rename, same inode. If `a/` were on another filesystem, the same command would be a copy and delete, and a power loss in the middle would leave a partial file at the destination and the original still in place. That is why large moves are done with `rsync` and verified.

### rm

```bash
ls -l work
rmdir work
```

```text
total 8
drwxr-xr-x 2 student student 4096 Dec 12 20:21 docs-copy
-rw-r----- 1 student student   29 Dec 12 20:22 renamed.txt
rmdir: failed to remove 'work': Directory not empty
```

Line by line: `rmdir` only removes empty directories and refuses with that message; it is the safe tool for cleanup. `rm -r` removes a tree, and `rm -rf` removes it without asking. The habit that prevents disaster is `ls` first, then `rm -ri`, then `rm -rf` only when you are certain.

## Files and configuration

| Option | Applies to | Effect |
|---|---|---|
| `-p` | mkdir, cp | Create parents; preserve attributes |
| `-a` | cp | Archive: recursive, preserve mode, times, links, ownership |
| `-r` | cp, rm | Recursive |
| `-i` | cp, mv, rm | Ask before overwriting or deleting |
| `-f` | rm | Never prompt |
| `-v` | all | Print what is happening, useful in scripts |
| `--preserve=timestamps` | cp | Specific attribute preservation |

## Guided walkthrough

1. Build a tree in one command.

   ```bash
   mkdir -p ~/lab/fs/work/drafts/2026 && find ~/lab/fs/work -type d
   ```

2. Create a file with a chosen timestamp.

   ```bash
   touch -d '2026-06-01 12:00' ~/lab/fs/work/drafts/2026/plan.md
   stat -c '%n %y' ~/lab/fs/work/drafts/2026/plan.md
   ```

3. Copy with and without preservation, and compare.

   ```bash
   cp ~/lab/fs/docs/notes.md ~/lab/fs/work/plain.md
   cp -a ~/lab/fs/docs/notes.md ~/lab/fs/work/preserved.md
   stat -c '%n %a %y' ~/lab/fs/work/plain.md ~/lab/fs/work/preserved.md
   ```

4. Rename within the same filesystem and confirm the inode is unchanged.

   ```bash
   ls -i ~/lab/fs/work/preserved.md
   mv ~/lab/fs/work/preserved.md ~/lab/fs/work/renamed.md
   ls -i ~/lab/fs/work/renamed.md
   ```

5. Practise safe deletion: list, then remove with confirmation.

   ```bash
   ls -la ~/lab/fs/work
   rm -ri ~/lab/fs/work/drafts
   ```

## Common mistakes

### `cp: omitting directory`

Cause: copying a directory without `-r` or `-a`.

Fix: `cp -a` for a faithful copy. `-r` is enough when you deliberately want fresh attributes.

### A restore has the wrong permissions

Cause: the backup was made with `cp -r` or `tar` without permissions.

Fix: use `cp -a`, `tar -p`, or `rsync -a` and test a restore rather than assuming.

### `mv: cannot move ... Invalid cross-device link`

Cause: source and destination are different filesystems and the tool refused, or a partial copy failed.

Fix: use `rsync -a --remove-source-files` and verify, or copy then delete deliberately.

### Files reappear after deletion

Cause: a process still holds the file open; the blocks are freed only when it closes.

Fix: `lsof +L1` finds deleted-but-open files; restart the process that holds them.

## Security notes

- `rm -rf $DIR/` with `DIR` empty becomes `rm -rf /`; quote and validate every variable in a destructive command.
- Never run `rm -rf` with a glob without listing the expansion first: `printf '%s
' *`.
- `cp -a` can copy ownership and extended attributes into a directory you intended to be unprivileged; check the result.
- `touch` can reset the timestamp an audit trail depends on; do not use it on evidence.

## Who uses this

- System administrators: these five commands are most of the job on day one.
- DevOps engineers: deployment scripts create, copy and replace files constantly.
- Network engineers: configuration backup scripts copy and rotate files.
- Security practitioners: timestamp manipulation and deleted-but-open files are investigation topics.
- Support staff: "copy this file to that folder" has a precise answer.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `cp` alias with `-i` | Common in `~/.bashrc` | Often `cp -i` via profile |
| `cp` implementation | uutils on Ubuntu 26.04 images | GNU coreutils |
| `rm` alias | Often `rm -i` | Often `rm -i` |

## Exercises

**Beginner.** Create a three-level directory tree with one command, put a file in the deepest level, and prove the timestamps with `stat`.

**Intermediate.** Copy the same file twice, once with `-p` and once without, and explain both differences in the output.

**Challenge.** Write the safest possible five-line cleanup for a directory tree in a script: it must list what it will delete, require confirmation, refuse to run as root, and handle spaces in names.

## Knowledge check

1. What does `-p` do for `mkdir`, and what does it do for `cp`?
2. When is `mv` a rename, and when is it a copy?
3. Why does `rm` not free space immediately in every case?
4. What does `rmdir` refuse to do?
5. What does `cp -a` preserve that `cp -r` does not?

## Summary and further reading

`mkdir -p` builds trees; `touch` sets times; `cp -a` preserves; `mv` renames within a filesystem and copies across; `rm` unlinks names and frees data only when the last name and last open handle are gone. List before you delete, and quote every variable.

- GNU coreutils manual: <https://www.gnu.org/software/coreutils/manual/coreutils.html>
- `man 1 cp`, `man 1 mv`, `man 1 rm` on your system

## Navigation

Previous: [ls, cd and pwd](04-ls-cd-pwd.md)
Next: [file, stat and tree](06-file-stat-and-tree.md)
Module: [Module 02 overview](README.md)
