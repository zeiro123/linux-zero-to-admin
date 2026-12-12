---
title: Hard links
module: 02
lesson: 08
difficulty: beginner
time: 20 minutes
prerequisites: [02-07]
---

# Hard links

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 02.07 |

## What you will be able to do

- Explain what a hard link is in terms of inodes and directory entries.
- Create one, prove it with the inode number, and delete one name without losing data.
- State the two things a hard link cannot do, and why.
- Recognise hard links in a backup tool's output and in a link count that looks wrong.

## Why it matters

A backup tool says it saved 400 GB in 2 GB of space. The explanation is hard links: unchanged files share inodes. An administrator who does not know this either distrusts the backup or, worse, deletes a "duplicate" and destroys the last copy of something.

Link counts also explain why deleting a file did not free space, and why `find -links +1` is a standard audit.

## In plain language

A file is a record in a filing cabinet. Its name is a label on the drawer. A hard link is a second label pointing at the same record.

Remove one label and the record is still there, under the other name. Remove the last label and the record is destroyed.

## Technically

A directory is a table mapping names to inode numbers. A **hard link** is an additional name for an existing inode, created with `ln` without `-s`.

The inode holds the metadata and the pointers to data blocks, and a **link count** of how many directory entries refer to it. `rm` decrements the count; the data is freed only when the count reaches zero *and* no process has the file open.

Two limits follow from the design:

- A hard link cannot span filesystems, because inode numbers are only unique within one filesystem.
- A hard link to a directory is not permitted for normal users, because it would create cycles in the directory tree that `fsck` could not resolve.

## Diagram

```mermaid
flowchart LR
    N1[report.txt] --> I[Inode 45055, links 2]
    N2[report-hard.txt] --> I
    I --> D[Data blocks]
    X[rm report.txt] --> I
    I --> L[Link count 1]
    L --> D
```

Both names point at one inode; deleting a name reduces the count, not the data.

## Commands

### ln

```bash
cd ~/lab/fs
ln docs/report.txt docs/report-hard.txt
ls -li docs
```

```text
total 12
44996 drwxr-xr-x 2 student student 4096 ...
45055 -rw-r----- 2 student student   29 ... report-hard.txt
45055 -rw-r----- 2 student student   29 ... report.txt
```

Line by line: identical inode numbers on the first field prove the two names are the same file. The `2` in the link column is the count. The sizes match because they are the same data.

### Proving the link

```bash
stat -c '%i %h %n' docs/report.txt docs/report-hard.txt
```

```text
45055 2 docs/report.txt
45055 2 docs/report-hard.txt
```

Line by line: `%i` inode, `%h` link count, `%n` name. When the inode and count match, the names are hard links.

### Deleting one name

```bash
rm docs/report-hard.txt
stat -c '%i %h %n' docs/report.txt
```

Line by line: the count returns to 1 and the data is untouched. Deleting the remaining name frees the blocks, unless a process holds the file open, in which case `lsof +L1` shows it.

## Files and configuration

| Tool | Use |
|---|---|
| `ln existing newname` | Create a hard link |
| `ln -s` | Create a symbolic link instead (lesson 02.09) |
| `find . -links +1` | Find files with more than one name |
| `stat -c '%h'` | Link count |
| `find / -samefile <path>` | Every name for the same inode |

## Guided walkthrough

1. Create a hard link and compare inodes.

   ```bash
   ln ~/lab/fs/docs/notes.md ~/lab/fs/docs/notes-copy.md
   ls -li ~/lab/fs/docs/notes*
   ```

2. Append to one name and show the other changes.

   ```bash
   echo extra >> ~/lab/fs/docs/notes.md
   tail -2 ~/lab/fs/docs/notes-copy.md
   ```

3. Delete the original name and confirm the data survives.

   ```bash
   rm ~/lab/fs/docs/notes.md
   cat ~/lab/fs/docs/notes-copy.md
   ```

4. Find every name for that inode.

   ```bash
   find ~/lab/fs -samefile ~/lab/fs/docs/notes-copy.md
   ```

5. Try to cross a filesystem and read the error.

   ```bash
   ln ~/lab/fs/docs/notes-copy.md /tmp/cross-fs-link 2>&1
   ```

## Common mistakes

### `Invalid cross-device link`

Cause: the two paths are on different filesystems.

Fix: use a symbolic link, or copy the file. A hard link is only possible within one filesystem.

### `ln: failed to create hard link ... Operation not permitted`

Cause: a directory hard link, or a filesystem that does not support them (some network and overlay filesystems).

Fix: use a symbolic link for directories; check the filesystem type with `findmnt`.

### Deleting a "duplicate" destroys data

Cause: two names, one inode; both were thought to be copies.

Fix: check the link count and inode before deleting. Copies have different inodes.

### A backup takes no space for unchanged files

Cause: the tool created hard links for unchanged files, which is normal for incremental schemes.

Fix: understand the scheme before pruning; deleting a "duplicate" in an older snapshot may remove the only name a file has in that snapshot.

## Security notes

- Hard links to a setuid binary inherit its permissions: a hard link to a privileged program is a privileged program. Some systems protect against this with mount options (`fs.protected_hardlinks`).
- A hard link lets one file have several owners if permissions allow; the inode keeps one owner.
- Backups that use hard links must preserve them, or a restore doubles the disk usage.

## Who uses this

- System administrators: backup tools, space accounting, `find -links +1` audits.
- DevOps engineers: overlay filesystems and image layers use the same idea.
- Network engineers: NFS and some appliances behave differently with links.
- Security practitioners: protected hard links are a kernel hardening knob.
- Support staff: "why did deleting not free space" is often an open file, not a link.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `fs.protected_hardlinks` | Enabled by default on current releases | Enabled by default |
| Link support on overlay filesystems | Depends on kernel and mount | Depends on kernel and mount |

## Exercises

**Beginner.** Create a hard link, prove the inode is shared, then delete one name and show the data still exists.

**Intermediate.** Use `find` to list every file in `/usr/bin` with a link count above one, and explain one result.

**Challenge.** A directory has two names for a 4 GB file and the filesystem is full. Explain what deleting one name frees, what deleting both frees, and what would still hold the space after both were deleted.

## Knowledge check

1. What does a directory entry contain?
2. What happens to the data when one of two hard links is deleted?
3. Why can a hard link not cross filesystems?
4. Why are directory hard links restricted?
5. How do you prove two names are hard links?

## Summary and further reading

A hard link is a second name for one inode. The link count tracks names, and data survives until the count reaches zero and no process holds the file. Inodes are unique per filesystem, which sets both limits.

- `man 1 ln`, `man 1 link`
- GNU coreutils `ln`: <https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html>
- `man 7 inode` on Linux for the inode structure

## Navigation

Previous: [Wildcards and brace expansion](07-wildcards-and-brace-expansion.md)
Next: [Symbolic links](09-symbolic-links.md)
Module: [Module 02 overview](README.md)
