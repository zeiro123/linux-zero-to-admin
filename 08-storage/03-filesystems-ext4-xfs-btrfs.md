---
title: ext4, XFS and Btrfs
module: 08
lesson: 03
difficulty: intermediate
time: 30 minutes
prerequisites: [08-02]
---

# ext4, XFS and Btrfs

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.02 |

## What you will be able to do

- Explain what a filesystem adds on top of a block device.
- Compare ext4, XFS and Btrfs on the properties that matter operationally.
- Create each one and read its metadata.
- State the growth and shrink limits before you need them.

## Why it matters

Choosing a filesystem is a decision you live with: XFS cannot shrink, ext4 has no built-in snapshots, Btrfs snapshots are cheap but need maintenance. Discovering that after the data is on the disk is expensive.

The good news is that all three are reliable; the differences are operational, not about correctness.

## In plain language

A filesystem organises a block device into files, directories, permissions and free space. It records what is where and keeps that record consistent.

Journaling means changes are written to a log first, so a crash does not leave a half-written structure.

## Technically

| Property | ext4 | XFS | Btrfs |
|---|---|---|---|
| Journal | yes | yes, metadata only | copy-on-write |
| Grow online | yes | yes | yes, with device add |
| Shrink | yes, offline | no | yes, online |
| Snapshots | no | no | yes, subvolumes |
| Checksums | metadata only | metadata only | data and metadata |
| Default on | Debian, Ubuntu | RHEL family | openSUSE, Fedora option |
| Max file | 16 TiB | 8 EiB | 16 EiB |

ext4 uses extents and delayed allocation, and can be checked online in some cases. XFS is allocation-group based, scales well on large filesystems and parallel I/O, and cannot be reduced in size at all: plan capacity conservatively. Btrfs gives subvolumes and snapshots, at the cost of more involved maintenance and a different failure profile.

## Diagram

```mermaid
flowchart LR
    B[Block device] --> F[Filesystem]
    F --> J[Journal or COW]
    F --> M[Metadata: inodes, extents]
    F --> D[Data blocks]
```

The filesystem is the layer that turns sectors into files.

## Commands

### ext4

```bash
mkfs.ext4 -q /dev/loop5 && echo "ext4 ok"
blkid /dev/loop5
```

```text
ext4 ok
/dev/loop5: UUID="c6a89003-a62d-4dc8-8cc3-ed894b0aaf0f" BLOCK_SIZE="4096" TYPE="ext4"
```

Line by line: `-q` suppresses the progress output; the UUID is generated at format time and is what `/etc/fstab` should reference. `BLOCK_SIZE=4096` is the filesystem block size, not the device sector size.

### XFS

```bash
mkfs.xfs -q /dev/loop5 && echo "xfs ok"      # fresh device; add -f to overwrite an existing filesystem
mount /dev/loop5 /mnt/x1 && xfs_info /mnt/x1 | head -4
```

```text
xfs ok
meta-data=/dev/loop5             isize=512    agcount=4, agsize=19200 blks
         =                       sectsz=512   attr=2, projid32bit=1
         =                       crc=1        finobt=1, sparse=1, rmapbt=1
```

Line by line: without `-f` this writes a fresh device only, which is why the same command on a device that already holds ext4 fails with "appears to contain an existing filesystem". `agcount` is the number of allocation groups, which XFS uses to parallelise; `crc=1` means metadata checksums are enabled; `reflink=1` enables copy-on-write clones. Note that this was a 300 MiB device and XFS accepted it; very small devices (under 300 MiB) are refused unless you force it.

### Btrfs

```bash
mkfs.btrfs -q /dev/loop6 2>/dev/null && echo "btrfs ok" || echo "btrfs-progs not installed"
```

Line by line: on this lab image `btrfs-progs` is not installed, so the command reports the missing tool rather than a filesystem result. Install `btrfs-progs` on a VM to try it; the subvolume commands are in lesson 08.07's snapshot discussion and the Btrfs manual.

## Files and configuration

| Item | Notes |
|---|---|
| `/etc/mke2fs.conf` | ext4 defaults |
| `tune2fs -l DEV` | ext4 parameters |
| `xfs_info MOUNT` | XFS geometry |
| `xfs_growfs MOUNT` | Grow XFS online |
| `resize2fs DEV` | Grow or shrink ext4 |
| `btrfs filesystem usage` | Btrfs allocation |

## Guided walkthrough

1. Format a loop device with ext4 and read its parameters.

   ```bash
   truncate -s 128M /tmp/t.img; L=$(sudo losetup -f --show /tmp/t.img)
   sudo mkfs.ext4 -q "$L"; sudo tune2fs -l "$L" | grep -E 'Block count|Inode count|Filesystem features' | head -3
   ```

2. Grow it.

   ```bash
   sudo umount /mnt/t 2>/dev/null; truncate -s 256M /tmp/t.img; sudo losetup -c "$L"
   sudo e2fsck -f -y "$L" >/dev/null; sudo resize2fs "$L"
   ```

3. Format XFS and note that shrinking is not offered.

   ```bash
   sudo mkfs.xfs -q -f "$L"; sudo mount "$L" /mnt/t; sudo xfs_growfs /mnt/t | head -3
   ```

4. Clean up.

   ```bash
   sudo umount /mnt/t; sudo losetup -d "$L"; rm -f /tmp/t.img
   ```

## Common mistakes

### XFS disk full and no way to shrink

Cause: the plan assumed ext4 behaviour.

Fix: XFS cannot shrink. Move data to a new, smaller filesystem instead.

### `mkfs.ext4` on a device with a filesystem

Cause: it looked empty in `lsblk`.

Fix: `blkid` and `wipefs -n` first; `mkfs` overwrites without asking.

### Growing the filesystem without growing the partition

Cause: the two steps are separate.

Fix: grow the partition (or LV) first, then `resize2fs` or `xfs_growfs` on the filesystem.

### Btrfs snapshots filling the disk

Cause: snapshots share blocks, so deleting files does not free space until references go.

Fix: `btrfs filesystem usage`, and delete old subvolumes explicitly.

## Security notes

- Encryption belongs below the filesystem (LUKS, lesson 08.09), not inside it.
- Filesystem-level quotas and project quotas are covered in lesson 08.13.
- `mkfs` on the wrong device is unrecoverable; some tools have `--dry-run` or require confirmation, do not rely on them.
- Btrfs send/receive can copy data to an untrusted location including metadata; treat it as a data export.

## Who uses this

- System administrators: capacity planning and repair.
- DevOps engineers: image filesystem choice.
- Network engineers: appliance storage.
- Security practitioners: data-at-rest and forensic acquisition.
- Support staff: "can we shrink this" is answered by the filesystem type.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default filesystem | ext4 | XFS |
| Shrink tooling | `resize2fs` | none for XFS |
| `btrfs-progs` | package available | package available |

## Exercises

**Beginner.** Create an ext4 and an XFS filesystem on two scratch devices and report their UUIDs and block sizes.

**Intermediate.** Show that XFS can be grown online but cannot be shrunk, using the tools' own output.

**Challenge.** Choose a filesystem for a 50 TiB backup target that must support snapshots, and justify the choice against the operational costs.

## Knowledge check

1. What does journaling protect against?
2. Which of the three cannot shrink?
3. Which one provides snapshots natively?
4. What is an allocation group?
5. Why must the partition or LV be grown before the filesystem?

## Summary and further reading

ext4 is the general default, XFS scales and never shrinks, Btrfs offers snapshots with more moving parts. All three are sound; the choice is about operations.

- `man 8 mkfs.ext4`, `man 8 mkfs.xfs`, `man 5 btrfs`
- `man 8 resize2fs`, `man 8 xfs_growfs`

## Navigation

Previous: [Partitions, MBR and GPT](02-partitions-mbr-and-gpt.md)
Next: [mkfs and mount](04-mkfs-and-mount.md)
Module: [Module 08 overview](README.md)
