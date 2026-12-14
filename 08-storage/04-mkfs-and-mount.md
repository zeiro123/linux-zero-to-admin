---
title: mkfs and mount
module: 08
lesson: 04
difficulty: beginner
time: 30 minutes
prerequisites: [08-03]
---

# mkfs and mount

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.03 |

## What you will be able to do

- Format a device and mount it with options that matter.
- Explain `ro`, `noexec`, `nosuid` and `nodev` and when to use them.
- Use bind mounts deliberately rather than by accident.
- Read `findmnt`, `mount` and `df` output correctly.

## Why it matters

Formatting and mounting are two separate steps, and most storage mistakes are a confusion between them: a filesystem that exists but is not mounted, or a mount that disappears at reboot because it only ever existed in memory.

Mount options are also the cheapest hardening available: `noexec` on `/tmp` costs nothing and stops a whole class of attack.

## In plain language

`mkfs` writes an empty filesystem. `mount` attaches that filesystem to a directory so you can use it.

`umount` detaches it, and nothing is remembered after a reboot unless it is in `/etc/fstab`.

## Technically

`mount` asks the kernel to attach a filesystem at a mount point. The kernel identifies the filesystem by type and device, and applies options: `ro`, `rw`, `noexec`, `nosuid`, `nodev`, `noatime`, `sync`, `discard`, `defaults`.

The mount point must be a directory; anything already there is hidden while the filesystem is mounted, which is a common source of "where did my files go".

Bind mounts attach an existing directory or file at a second location without a new filesystem, which is how many container mounts work.

## Diagram

```mermaid
flowchart LR
    D[Device with filesystem] --> M[mount at /mnt/data]
    M --> V[Visible in the directory tree]
    U[umount] --> G[Gone until fstab mounts it]
```

`mkfs` and `mount` are independent: either can exist without the other.

## Commands

### Mount and read the result

```bash
mount /dev/loop2 /mnt/d1 && echo mounted
findmnt -no SOURCE,FSTYPE,OPTIONS /mnt/d1
df -h /mnt/d1 | tail -1
```

```text
mounted
/dev/loop2 ext4 rw,relatime
/dev/loop2      224M  152K  206M   1% /mnt/d1
```

Line by line: the mount succeeded; `findmnt` shows the source, type and effective options, including `relatime` which the kernel adds by default; `df -h` shows size and use in human units. Note that `df` shows 224M for a 256M device, because filesystem metadata consumes some space.

### Remount read-only

```bash
mount -o remount,ro /mnt/d1 && echo "remount ro ok"
touch /mnt/d1/x
```

```text
remount ro ok
touch: cannot touch '/mnt/d1/x': Read-only file system
```

Line by line: `remount` changes options without unmounting, which is how you freeze a filesystem for a snapshot or investigation. The write then fails with `Read-only file system`, a different error from a permission denial.

## Files and configuration

| Option | Effect |
|---|---|
| `ro` / `rw` | Read-only or read-write |
| `noexec` | Cannot execute binaries from this mount |
| `nosuid` | SUID and SGID bits ignored |
| `nodev` | Device nodes not interpreted |
| `noatime` | Do not update access times, less write load |
| `sync` | Write through, slower but durable |
| `discard` | Issue TRIM on delete, for SSDs |
| `defaults` | `rw,suid,dev,exec,auto,nouser,async` |

## Guided walkthrough

1. Create, format and mount a scratch device.

   ```bash
   sudo truncate -s 128M /tmp/m.img; L=$(sudo losetup -f --show /tmp/m.img)
   sudo mkfs.ext4 -q "$L"; sudo mkdir -p /mnt/m; sudo mount "$L" /mnt/m
   findmnt -no SOURCE,FSTYPE,OPTIONS /mnt/m
   ```

2. Add hardening options and prove one of them.

   ```bash
   sudo mount -o remount,noexec,nosuid,nodev /mnt/m
   printf '#!/bin/sh\necho hi\n' | sudo tee /mnt/m/s.sh >/dev/null; sudo chmod 755 /mnt/m/s.sh
   /mnt/m/s.sh
   ```

3. Make a bind mount and show that it is the same inode.

   ```bash
   sudo mkdir -p /mnt/bind; sudo mount --bind /mnt/m /mnt/bind
   stat -c '%i %n' /mnt/m/s.sh /mnt/bind/s.sh
   ```

4. Unmount in reverse order.

   ```bash
   sudo umount /mnt/bind; sudo umount /mnt/m; sudo losetup -d "$L"; rm -f /tmp/m.img
   ```

## Common mistakes

### Files disappeared after mounting

Cause: the mount point had files in it, now hidden.

Fix: unmount to see them again; never mount over a populated directory.

### `target is busy`

Cause: a process has the filesystem open or your shell is inside it.

Fix: `fuser -vm /mnt/m` or `lsof +D /mnt/m`, then change directory and retry.

### `mount: wrong fs type`

Cause: the device is unformatted, or the type is guessed wrongly.

Fix: `blkid` the device; specify `-t`.

### Mount vanishes at reboot

Cause: it was never in `/etc/fstab`.

Fix: lesson 08.05.

## Security notes

- `noexec`, `nosuid` and `nodev` on `/tmp`, `/home` and removable media remove a large attack surface.
- A writable mount over a privileged directory is an escalation path.
- `remount` can silently widen options if you forget to repeat them; check with `findmnt` afterwards.
- Bind mounts can expose a subtree into a container with different expectations; audit them in compose files and units.

## Who uses this

- System administrators: daily mounting and option changes.
- DevOps engineers: volume mounts in containers and units.
- Network engineers: appliance mounts.
- Security practitioners: hardening options are a standard control.
- Support staff: "the disk is full but /mnt is empty" is a mount question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Defaults | `relatime` | `relatime` |
| `mount` | util-linux | util-linux |
| `findmnt` | util-linux | util-linux |

## Exercises

**Beginner.** Mount a scratch filesystem and report the exact options in effect.

**Intermediate.** Remount with `noexec` and prove that a script there no longer runs.

**Challenge.** Design the mount options for `/tmp`, `/home` and a shared data disk, justifying each option against a specific risk.

## Knowledge check

1. What does `mkfs` do that `mount` does not?
2. What happens to files already in a directory you mount over?
3. What does `noexec` prevent?
4. What is a bind mount?
5. Why does `df` show less space than the device size?

## Summary and further reading

`mkfs` writes a filesystem, `mount` attaches it, and nothing persists without `/etc/fstab`. Options are the cheapest hardening and the easiest thing to forget when remounting.

- `man 8 mount`, `man 8 findmnt`, `man 5 fstab`
- `man 8 fuser`, `man 8 lsof`

## Navigation

Previous: [ext4, XFS and Btrfs](03-filesystems-ext4-xfs-btrfs.md)
Next: [/etc/fstab and persistent mounts](05-etc-fstab-and-persistent-mounts.md)
Module: [Module 08 overview](README.md)
