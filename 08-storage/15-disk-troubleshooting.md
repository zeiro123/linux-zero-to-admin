---
title: Disk troubleshooting
module: 08
lesson: 15
difficulty: intermediate
time: 30 minutes
prerequisites: [08-14]
---

# Disk troubleshooting

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.14 |

## What you will be able to do

- Distinguish a full-disk problem from an inode problem.
- Find what is consuming space and what is holding a deleted file open.
- Interpret a read-only remount and a SMART warning.
- Decide between `fsck`, a restore and a rebuild.

## Why it matters

"Disk full" is three different faults with three different fixes, and the error message is often just `No space left on device`. Guessing wastes the outage.

## In plain language

Space can run out in bytes or in file slots. Deleting a file frees neither if a process still has it open.

A filesystem that remounts read-only has usually found an inconsistency and protected itself.

## Technically

- `df -h` shows block usage; `df -i` shows inode usage.
- `du` shows what directories consume; a deleted-but-open file appears in neither `du` nor `df` agreement, and is found with `lsof +L1`.
- A read-only remount is recorded in `dmesg` with the filesystem error that caused it.
- `smartctl -a` reads disk health; `dmesg` shows I/O errors as they happen.

## Diagram

```mermaid
flowchart TD
    E[No space left on device] --> D{df -h full?}
    D -->|yes| S[Find the consumer: du, lsof +L1]
    D -->|no| I{df -i full?}
    I -->|yes| N[Too many files or a runaway directory]
    I -->|no| Q[Quota, or a full parent filesystem]
```

The first split in the diagnosis decides everything else.

## Commands

### Inodes: full disk, empty bytes

```bash
df -i /mnt/t | tail -1
df -h /mnt/t | tail -1
```

```text
tmpfs             100   100     0 100% /mnt/t
tmpfs            10M     0   10M   0% /mnt/t
```

Line by line: the filesystem is 100 percent out of inodes while 0 percent of its bytes are used. In this demo a tmpfs was mounted with `nr_inodes=100` and one hundred empty files created it; the attempt to create file 101 failed with `No space left on device` while `df -h` still showed 10M free. This is the exact confusion the lesson exists to prevent.

### Bytes: real exhaustion

```bash
dd if=/dev/zero of=/mnt/full/big bs=1M count=20
df -h /mnt/full | tail -1
```

```text
dd: IO error: No space left on device
/dev/loop5      3.5M  3.2M     0 100% /mnt/full
```

Line by line: an 8 MiB filesystem, an attempt to write 20 MiB, and the write fails partway with the space exhausted. Note that `df` reports 3.5M of usable space for an 8M device: metadata and reserved blocks are already accounted for.

### What is consuming space

```bash
du -xh --max-depth=1 /usr 2>/dev/null | sort -rh | head -3
```

```text
106M	/usr
47M	/usr/lib
40M	/usr/bin
```

Line by line: `-x` stays on one filesystem so network mounts do not skew the answer, `--max-depth=1` limits the walk, and sorting by human sizes gives the top consumers. Drill down by increasing the depth on the largest entry.

## Files and configuration

| Command | Purpose |
|---|---|
| `df -h`, `df -i` | Bytes and inodes |
| `du -xh --max-depth=1` | Directory consumption |
| `lsof +L1` | Deleted files still open |
| `dmesg -T \| tail` | Kernel I/O errors |
| `smartctl -a DEV` | Disk health |
| `lost+found` | Orphaned inodes after fsck |

## Guided walkthrough

1. Reproduce inode exhaustion on a tmpfs.

   ```bash
   sudo mount -t tmpfs -o size=10M,nr_inodes=100 tmpfs /mnt/t
   for i in $(seq 1 120); do : > /mnt/t/f$i 2>/dev/null || { echo "failed at $i"; break; }; done
   df -i /mnt/t | tail -1; df -h /mnt/t | tail -1
   sudo umount /mnt/t
   ```

2. Find a deleted file held open.

   ```bash
   sudo lsof +L1 2>/dev/null | head -3
   ```

3. Read a read-only remount from the kernel log.

   ```bash
   dmesg -T 2>/dev/null | grep -iE 'remount|I/O error|EXT4-fs error' | tail -3
   ```

4. Check disk health where available.

   ```bash
   sudo smartctl -H /dev/sda 2>/dev/null | tail -3 || echo "smartmontools not installed"
   ```

## Common mistakes

### `du` does not match `df`

Cause: deleted files still held open, or a mount hiding files.

Fix: `lsof +L1`, and unmount to check for hidden data.

### `fsck` on a mounted filesystem

Cause: it seems like the fix.

Fix: it corrupts. Unmount first, or run at boot; use `-n` to inspect only.

### Read-only filesystem treated as a permission problem

Cause: the write failed with a permission-like error.

Fix: `dmesg` for the filesystem error that caused the remount.

### Deleting the largest file without checking what it is

Cause: size is the only criterion.

Fix: check the open file list; deleting an active log frees nothing.

## Security notes

- Disk full stops logging: the absence of logs during an incident is often this.
- A read-only remount can be the result of an I/O error caused by failing hardware, not an attack.
- `smartctl` and `dmesg` are early-warning sources; monitor them rather than reading them after failure.
- Attackers fill disks to disable audit; quota and free-space alerts are the control.

## Who uses this

- System administrators: the most common storage ticket.
- DevOps engineers: container and volume space.
- Network engineers: appliance storage alarms.
- Security practitioners: logging continuity.
- Support staff: first-line triage of "disk full".

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `smartmontools` | package | package |
| Default reserved blocks | 5 percent | 5 percent |
| `xfs_repair` | for XFS | for XFS |

## Exercises

**Beginner.** Show a filesystem that is full by inode but not by bytes.

**Intermediate.** Find all deleted files still open by processes, and explain why freeing them requires restarting the holder.

**Challenge.** A production filesystem remounted read-only at 03:00. Write the investigation order, the safe recovery, and the follow-up that prevents recurrence.

## Knowledge check

1. Which command distinguishes inode exhaustion from byte exhaustion?
2. Why can `du` be smaller than `df`?
3. What does a read-only remount usually indicate?
4. What does `lsof +L1` find?
5. Why must `fsck` run unmounted?

## Summary and further reading

Space runs out in bytes or inodes, and deleted-but-open files free neither. Read `dmesg` for remount causes, `smartctl` for hardware, and always unmount before `fsck`.

- `man 1 df`, `man 1 du`, `man 8 lsof`, `man 8 smartctl`
- `man 8 e2fsck`, `man 8 xfs_repair`

## Navigation

Previous: [SAN, NAS and storage networks](14-san-nas-and-storage-networks.md)
Next: [Module 09: Networking](../09-networking/README.md)
Module: [Module 08 overview](README.md)
