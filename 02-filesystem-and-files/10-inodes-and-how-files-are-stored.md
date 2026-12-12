---
title: Inodes and how files are stored
module: 02
lesson: 10
difficulty: intermediate
time: 30 minutes
prerequisites: [02-09]
---

# Inodes and how files are stored

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 02.09 |

## What you will be able to do

- Describe what an inode holds and what it does not.
- Explain how a directory maps names to data.
- Diagnose "no space left on device" when `df` says there is space.
- Explain why `df` and `du` disagree, and which to trust for what.

## Why it matters

A mail server stops accepting mail with `No space left on device` while `df -h` reports 40 percent free. The filesystem has run out of inodes, not blocks: hundreds of thousands of tiny queue files exhausted the table designed for fewer, larger files. The fix is different from deleting a big file, and the diagnosis requires knowing that inodes exist.

This is one of the classic production surprises, and it is entirely explicable once you know the structure.

## In plain language

A filesystem is a warehouse with two kinds of space: shelves for boxes, and an index card for each box. Data goes on shelves. The card records size, owner, permissions and where the box sits.

`df -h` reports shelf space. `df -i` reports index cards. You can run out of either.

## Technically

An **inode** is a fixed-size structure per file that holds: mode and type, owner and group, size, timestamps, link count, and pointers to data blocks (direct, indirect, double and triple indirect in classic designs; extents in modern ones). It does **not** hold the filename.

The **directory** is a file whose content maps names to inode numbers. That separation explains hard links, renames and the fact that a file can have several names but only one inode.

The inode table is allocated when the filesystem is created. A filesystem created with a small bytes-per-inode ratio has fewer inodes; a mail queue or a cache of millions of small files can exhaust it while blocks remain free.

`df -i` shows inodes used; `du` sums allocated blocks by walking directories; `df` asks the filesystem for its own accounting. They can disagree because of deleted-but-open files, sparse files, and files hidden under mount points.

## Diagram

```mermaid
flowchart TD
    D[Directory file: name to inode] --> I[Inode: mode, owner, size, times, block pointers]
    I --> B1[Direct block]
    I --> B2[Indirect block]
    B2 --> B3[More data blocks]
    I --> N[Link count]
```

The name lives in the directory; everything else lives in the inode.

## Commands

### df -i

```bash
df -i ~
```

```text
Filesystem      Inodes  IUsed   IFree IUse% Mounted on
/dev/sdf      67108864  45191 67063673    1% /
```

Line by line: total inodes, used, free, percentage, mount point. A filesystem at 100 percent `IUse%` cannot create a file even with free blocks. The column to watch on a mail server or a container host is `IUse%`.

### stat and ls -i

```bash
stat -c '%i %h %s %n' ~/lab/fs/docs/* 
ls -i ~/lab/fs/docs
```

Line by line: inode number, link count, size, name. `ls -i` prints the inode first, which is the quickest way to compare two names.

### du and df

```bash
du -sh ~/lab/fs
df -h ~ | tail -1
```

```text
32K	/home/student/lab/fs
/dev/sdf       1007G  1.6G  955G   1% /
```

Line by line: `du` walked the tree and summed allocated blocks; `df` asked the filesystem. `du` reports what it can see; `df` reports what the kernel knows, including space held by deleted files that are still open.

## Files and configuration

| Tool | Answers |
|---|---|
| `df -h` | Blocks free per filesystem |
| `df -i` | Inodes free per filesystem |
| `du -sh` | Blocks used by a tree |
| `du -x` | Same, without crossing into other filesystems |
| `lsof +L1` | Deleted files still open, holding space |
| `find / -xdev -inum <n>` | Every name for an inode |

## Guided walkthrough

1. Read the inode table usage.

   ```bash
   df -i ~
   ```

2. Compare `df` and `du` for the same tree.

   ```bash
   du -sh ~/lab/fs; df -h ~ | tail -1
   ```

3. Show that a rename does not change the inode.

   ```bash
   ls -i ~/lab/fs/docs/report.txt
   mv ~/lab/fs/docs/report.txt ~/lab/fs/docs/report-renamed.txt
   ls -i ~/lab/fs/docs/report-renamed.txt
   ```

4. Create many small files in a scratch directory and watch `IUsed` rise, then remove them.

   ```bash
   mkdir -p ~/lab/many && cd ~/lab/many
   for i in $(seq 1 500); do : > "f$i"; done
   df -i ~ | tail -1
   cd ~ && rm -rf ~/lab/many
   ```

5. Find a deleted file still held open, if you have one.

   ```bash
   lsof +L1 2>/dev/null | head -5 || echo "lsof not installed"
   ```

## Common mistakes

### `No space left on device` with free blocks

Cause: inode exhaustion.

Fix: `df -i`, find the directory with millions of files (`du -a | sort -n | tail` or count with `find | wc -l`), delete or archive them. Long term, recreate the filesystem with a smaller bytes-per-inode ratio if the workload needs it.

### `du` totals less than `df` shows used

Cause: deleted files still open, files hidden under mount points, or reserved blocks.

Fix: `lsof +L1`, `findmnt` to find nested mounts, and remember ext4 reserves 5 percent for root by default.

### A file seems to vanish when a filesystem is mounted over a directory

Cause: the mount hides the underlying directory contents.

Fix: mount to a dedicated empty directory; if data is hidden, access it from a bind mount or unmount temporarily.

## Security notes

- Deleted-but-open files are a forensic goldmine and a data-retention problem: the data is still on disk.
- Inode exhaustion is a denial-of-service vector if an unprivileged user can create unlimited files; quotas and `fs.inotify` limits matter.
- Inode numbers are stable identifiers within a filesystem, which makes them useful for integrity monitoring.

## Who uses this

- System administrators: the classic mail-queue and cache incident.
- DevOps engineers: container images with many small layers exhaust inodes on some storage drivers.
- Network engineers: appliances with small filesystems hit this first.
- Security practitioners: deleted-but-open files and inode reuse matter in forensics.
- Support staff: "disk full" needs `df -h` and `df -i` before any advice.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default root filesystem | ext4 | XFS |
| Inode allocation | Fixed at `mkfs` time (ext4) | Dynamic (XFS) |
| `df -i` on XFS | Reports large synthetic totals | Reports real allocation |

XFS allocates inodes dynamically, so inode exhaustion is far less common; ext4's fixed table is the source of the classic failure.

## Exercises

**Beginner.** Record `df -h` and `df -i` for your root filesystem and explain what each percentage means.

**Intermediate.** Create 1000 empty files, record `IUsed` before and after, then delete them and confirm it returns.

**Challenge.** A filesystem reports 100 percent inode use with 60 percent blocks free. Write the diagnosis, three candidate directories, and the commands you would run in order, including how to avoid deleting files a process still needs.

## Knowledge check

1. What does an inode hold, and what does it not hold?
2. Where does the filename live?
3. How do you check inode usage?
4. Why can `df` and `du` disagree?
5. Why is inode exhaustion rarer on XFS?

## Summary and further reading

Inodes hold metadata and block pointers; directories map names to inodes. Two resources can run out: blocks and inodes. `df -h` and `df -i` answer different questions, and `du` sees only what it can walk.

- `man 7 inode`, `man 1 df`, `man 1 du`
- ext4 documentation: <https://docs.kernel.org/filesystems/ext4/>
- XFS documentation: <https://docs.kernel.org/filesystems/xfs/index.html>

## Navigation

Previous: [Symbolic links](09-symbolic-links.md)
Next: [find and locate](11-find-and-locate.md)
Module: [Module 02 overview](README.md)
