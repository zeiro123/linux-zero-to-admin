---
title: Partitions, MBR and GPT
module: 08
lesson: 02
difficulty: intermediate
time: 25 minutes
prerequisites: [08-01]
---

# Partitions, MBR and GPT

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 08.01 |

## What you will be able to do

- Explain what a partition table is and why two schemes exist.
- Choose GPT over MBR and know the limits of each.
- Create, inspect and delete partitions with `parted` or `fdisk`.
- Explain alignment and why starting at 1 MiB is the default.

## Why it matters

A partition table is the map that says where filesystems live on a disk. Getting it wrong loses the whole disk, and choosing MBR on a large disk silently caps what you can use.

Alignment is the quieter issue: misaligned partitions cost performance on every I/O.

## In plain language

A partition is a contiguous range of sectors with a type. The table records the ranges.

MBR is the old scheme with four slots; GPT is the modern one with 128 slots, backups and checksums.

## Technically

| | MBR | GPT |
|---|---|---|
| Max disks | 2 TiB | about 9.4 ZiB |
| Primary partitions | 4, extended workaround | 128 typical |
| Table copies | 1, in the first sector | primary plus backup at end |
| Integrity | none | CRC32 per header and entry array |
| Boot | BIOS boot code | EFI System Partition |

GPT keeps a backup header at the last sector, so a damaged primary can be recovered. It also identifies partitions by GUID, independent of order.

Alignment: modern disks have 4096-byte physical sectors and 512-byte logical ones. Starting a partition at 1 MiB (2048 sectors) aligns it to any common geometry, so `parted` and `fdisk` default to that.

## Diagram

```mermaid
flowchart TD
    D[Disk] --> P1[Partition 1 at 1MiB]
    D --> P2[Partition 2]
    D --> B[Backup GPT header at end]
    P1 --> F1[Filesystem ext4]
    P2 --> F2[Filesystem xfs]
```

A GPT disk carries its own backup map.

## Commands

### Create a table and two partitions

```bash
parted -s /dev/loop2 mklabel gpt
parted -s /dev/loop2 mkpart primary ext4 1MiB 200MiB
parted -s /dev/loop2 mkpart primary ext4 200MiB 400MiB
parted -s /dev/loop2 unit MiB print
```

```text
Number  Start    End     Size    File system  Name     Flags
 1      1.00MiB  200MiB  199MiB               primary
 2      200MiB   400MiB  200MiB               primary
```

Line by line: `mklabel gpt` writes a new table, destroying whatever was there. Each `mkpart` names the partition, gives a hint at the filesystem type and a start and end. The print shows the start at exactly 1 MiB, which is the alignment default. `Filesystem` is empty because `mkfs` has not run yet: `parted` records the hint, it does not format.

### Seeing the partitions

```bash
lsblk /dev/loop2 -o NAME,SIZE,TYPE,FSTYPE
```

```text
NAME       SIZE TYPE FSTYPE
loop2      512M loop
|-loop2p1  199M part
`-loop2p2  200M part
```

Line by line: the kernel exposes each partition as a separate block device named after the disk. Whether `/dev/loop2p1` exists as a node depends on `udev`; in a minimal container without `udev` the kernel entry exists but the `/dev` node may not, and `mkfs` then fails on a path that `lsblk` reports.

## Files and configuration

| Command | Purpose |
|---|---|
| `parted -s DEV print` | Show the table |
| `parted -s DEV mklabel gpt` | Write a new table, destructive |
| `parted -s DEV mkpart ...` | Add a partition |
| `parted -s DEV rm N` | Delete a partition |
| `fdisk DEV` | Interactive, `g` makes GPT |
| `sgdisk` | Scriptable GPT tool |
| `wipefs -n DEV` | Show signatures without removing |

## Guided walkthrough

1. Inspect an existing disk's table.

   ```bash
   sudo parted -s /dev/sdb print 2>&1 | head -8
   ```

2. Create a table and one partition on a scratch loop device.

   ```bash
   truncate -s 128M /tmp/p.img; L=$(sudo losetup -f --show /tmp/p.img)
   sudo parted -s "$L" mklabel gpt; sudo parted -s "$L" mkpart primary ext4 1MiB 64MiB
   sudo parted -s "$L" unit MiB print | tail -6
   ```

3. Confirm alignment.

   ```bash
   sudo parted -s "$L" unit s print | tail -4
   ```

4. Remove the partition and the loop device.

   ```bash
   sudo parted -s "$L" rm 1; sudo losetup -d "$L"; rm -f /tmp/p.img
   ```

## Common mistakes

### `parted` refuses a partition that overlaps

Cause: an existing partition occupies the range.

Fix: read `print` first; ranges must not overlap, and `parted` will not reorder silently.

### MBR chosen on a 4 TiB disk

Cause: an old guide or a BIOS-only boot.

Fix: only the first 2 TiB is addressable. Use GPT unless the firmware truly cannot boot it.

### Partition table lost after a crash

Cause: the primary GPT header was damaged.

Fix: `sgdisk --verify` and restore from the backup with `sgdisk -e` or `gdisk`'s repair option.

### `mkfs` on a partition that does not exist as a node

Cause: no `udev` to create `/dev/sdb1`, common in containers.

Fix: `partx -a DEV`, or run on a real system; `lsblk` shows the kernel's view either way.

## Security notes

- Repartitioning destroys data; there is no undo beyond a backup.
- A partition table can hide data: an unlisted partition is invisible to `lsblk` on a mounted-disk view but present on the device.
- GPT has no boot password; bootloader passwords are a separate control.
- `wipefs` removes filesystem signatures while leaving the partition table, which is the right tool before reusing a disk.

## Who uses this

- System administrators: provisioning and resizing.
- DevOps engineers: cloud images and cloud-init partitioning.
- Network engineers: appliance storage layout.
- Security practitioners: hidden partitions and evidence preservation.
- Support staff: "add a disk" starts with a table.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `parted` | installed | installed |
| `fdisk` | util-linux | util-linux |
| `sgdisk` | `gdisk` package | `gdisk` package |

## Exercises

**Beginner.** Show the partition table of a scratch device and identify each partition's start sector.

**Intermediate.** Create a GPT table with two aligned partitions and prove the start sector is a multiple of 2048.

**Challenge.** A disk reports 4 TiB but only 2 TiB is usable. Diagnose the cause, state what is at risk in converting, and write the conversion steps for a disk with no data.

## Knowledge check

1. How many primary partitions does MBR allow?
2. Where is the GPT backup header?
3. What is a partition aligned to, and why?
4. What does `mkpart` not do?
5. What tool shows signatures before you destroy them?

## Summary and further reading

GPT is the default for good reasons: size, copies and checksums. Align to 1 MiB, read the table before writing to it, and remember that `mkpart` maps the disk without formatting anything.

- `man 8 parted`, `man 8 fdisk`, `man 8 sgdisk`
- `man 8 wipefs`

## Navigation

Previous: [Block devices and device names](01-block-devices-and-device-names.md)
Next: [ext4, XFS and Btrfs](03-filesystems-ext4-xfs-btrfs.md)
Module: [Module 08 overview](README.md)
