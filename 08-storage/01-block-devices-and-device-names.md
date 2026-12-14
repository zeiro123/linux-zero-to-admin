---
title: Block devices and device names
module: 08
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [07-09]
---

# Block devices and device names

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 07 |

## What you will be able to do

- Read `lsblk` output and name what each device is.
- Explain SATA, NVMe, virtio and loop naming schemes.
- Explain why `/dev/sdb` may be a different disk after a reboot.
- Use UUIDs and labels instead of device names.

## Why it matters

Every storage task starts by identifying the right device, and the wrong letter is how people format the wrong disk. Device names are assigned by discovery order, and discovery order changes when hardware changes.

The UUID never changes because it lives in the filesystem, not in the kernel's enumeration.

## In plain language

A block device is a disk or something that behaves like one. The kernel gives each a name when it finds it.

`/dev/sda` is the first SCSI-like disk, `sdb` the second. NVMe disks are named by controller and namespace instead.

## Technically

| Pattern | Meaning |
|---|---|
| `/dev/sda`, `/dev/sdb` | SCSI, SATA, USB, virtio disks in discovery order |
| `/dev/nvme0n1` | NVMe controller 0, namespace 1 |
| `/dev/nvme0n1p1` | First partition on that NVMe disk |
| `/dev/vda` | virtio disk in some hypervisors |
| `/dev/mapper/name` | Device-mapper target: LVM or LUKS |
| `/dev/loopN` | Loop device, a file used as a block device |

`udev` creates the device nodes and the `/dev/disk/by-*` symlinks: `by-uuid`, `by-label`, `by-path`, `by-id`. Those symlinks are stable; the kernel names are not.

## Diagram

```mermaid
flowchart LR
    K[Kernel discovers disk] --> N["/dev/sdb assigned by order"]
    N --> U[udev creates by-uuid symlink]
    U --> F["/etc/fstab uses UUID"]
    N -.->|may change| B[Boot enumeration changes name]
```

The name is an accident of ordering; the UUID is a property of the data.

## Commands

### Reading the layout

```bash
lsblk
```

```text
NAME  MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
loop0   7:0    0 792.2M  1 loop
loop1   7:1    0 611.3M  1 loop
sda     8:0    0 722.9M  1 disk
sdb     8:16   0  97.4M  1 disk
sdc     8:32   0     2G  0 disk [SWAP]
sdd     8:48   0     1T  0 disk /etc/resolv.conf
                                /etc/hosts
```

Line by line: `RM` 1 means removable, `RO` 1 means read-only, `TYPE` distinguishes `disk` from `part` and `loop`. `sdc` is in use as swap, shown in brackets because it has no mount point. `sdd` carries bind-mounted files, which is how a container receives `/etc/hosts` from the host. The last column is where the device is mounted, if anywhere.

### The stable names

```bash
ls -l /dev/disk/by-uuid/ | head -3
blkid /dev/sda 2>/dev/null | cut -c1-80
```

Line by line: `by-uuid` holds symlinks from UUID to the current kernel name; `blkid` prints the filesystem UUID, type and label. A UUID starts with the filesystem, so it survives re-cabling and controller changes.

## Files and configuration

| Path | Purpose |
|---|---|
| `/dev/disk/by-uuid/` | UUID to device symlinks |
| `/dev/disk/by-label/` | Label to device symlinks |
| `/dev/disk/by-id/` | Serial and model based names |
| `/sys/block/` | Kernel view of each block device |
| `lsblk -f` | Filesystem, label, UUID, mount point |
| `blkid` | Filesystem identity per device |

## Guided walkthrough

1. List devices with filesystem details.

   ```bash
   lsblk -f
   ```

2. Show the stable identifiers.

   ```bash
   ls -l /dev/disk/by-uuid/ 2>/dev/null | head -5
   ```

3. Find which device backs a mount point.

   ```bash
   findmnt -no SOURCE,TARGET,FSTYPE /
   ```

4. Watch a device appear and disappear with `udevadm monitor` while plugging a USB stick into a VM (not available in a container).

## Common mistakes

### Using `/dev/sdb` in `/etc/fstab`

Cause: it worked when it was written.

Fix: use `UUID=`; the letter changes with discovery order, the UUID does not.

### Formatting a whole disk that had partitions

Cause: `/dev/sdb` and `/dev/sdb1` look similar.

Fix: read `lsblk` first; `mkfs` on the disk destroys the table and all partitions.

### `lsblk` shows a size but no filesystem

Cause: the device is unformatted, or holds a filesystem type the tool cannot read.

Fix: `blkid` for the raw probe, then `wipefs -n` before reusing it.

## Security notes

- `wipefs -a` and `blkdiscard` destroy data irreversibly; confirm with `lsblk` twice.
- Device names are not a security boundary; anyone with write access to the block device owns the data on it.
- Encrypted devices appear as `/dev/mapper/...`, so the mapping is visible even when the content is not.
- Hot-plugged devices appear without warning; `udev` rules can restrict what is mounted automatically.

## Who uses this

- System administrators: every storage task begins here.
- DevOps engineers: cloud volumes attach as different names on different boots.
- Network engineers: SAN LUNs appear as SCSI disks.
- Security practitioners: device inventory and data-at-rest questions.
- Support staff: "which disk is which" is asked before every change.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `lsblk` | util-linux | util-linux |
| `blkid` | util-linux | util-linux |
| NVMe naming | same | same |

## Exercises

**Beginner.** List all block devices with their filesystems and identify one that has no filesystem.

**Intermediate.** Show the UUID of a filesystem and the `by-uuid` symlink that points to its device.

**Challenge.** Explain, with commands, how you would prove which device a mount point uses after a reboot changed the letters.

## Knowledge check

1. What does the first letter of `/dev/sda` indicate?
2. How are NVMe partitions named?
3. What creates `/dev/disk/by-uuid`?
4. Why do device names change between boots?
5. What should `/etc/fstab` use instead?

## Summary and further reading

Device names are discovery-order accidents; UUIDs and labels are properties of the data. Read `lsblk -f` before touching anything and never trust a letter in a config file.

- `man 8 lsblk`, `man 8 blkid`, `man 8 udev`
- `man 5 fstab`

## Navigation

Previous: [Module 07 overview](../07-packages-and-software/README.md)
Next: [Partitions, MBR and GPT](02-partitions-mbr-and-gpt.md)
Module: [Module 08 overview](README.md)
