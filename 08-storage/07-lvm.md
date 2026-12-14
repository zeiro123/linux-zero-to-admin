---
title: LVM
module: 08
lesson: 07
difficulty: intermediate
time: 35 minutes
prerequisites: [08-06]
---

# LVM

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 08.06 |

## What you will be able to do

- Explain physical volumes, volume groups and logical volumes.
- Create a volume group and a logical volume from scratch.
- Grow a filesystem online and shrink one safely.
- Use snapshots for short-lived rollback points.

## Why it matters

Partitions are fixed; LVM is not. A volume group pools space from several disks, and logical volumes can be grown, moved and snapshotted without repartitioning. That flexibility is why the default RHEL and Ubuntu server installs use it.

The cost is another layer to understand when something goes wrong at boot.

## In plain language

A physical volume is a disk or partition handed to LVM. A volume group is a pool made from one or more physical volumes. A logical volume is a slice of that pool you format and mount.

Think of it as partitions you can resize, spread across disks, and photograph.

## Technically

`pvcreate` writes an LVM label; `vgcreate` assembles a pool; `lvcreate` allocates extents from the pool. Extents are fixed-size chunks, typically 4 MiB.

Growing is two steps: extend the logical volume, then grow the filesystem. Shrinking is the reverse and only safe offline, and only for filesystems that support it.

Snapshots are copy-on-write: the original keeps its blocks until they change, and the snapshot stores the originals. They are not backups, because they live on the same pool.

## Diagram

```mermaid
flowchart LR
    P1[/dev/sdb/] --> PV[Physical volume]
    P2[/dev/sdc/] --> PV2[Physical volume]
    PV --> VG[Volume group]
    PV2 --> VG
    VG --> LV1[Logical volume /]
    VG --> LV2[Logical volume /data]
```

One pool, many slices; space can move between them.

## Commands

### The normal sequence

```bash
pvcreate /dev/sdb
vgcreate vgdata /dev/sdb
lvcreate -L 200M -n lv1 vgdata
pvs; vgs; lvs
```

Line by line: `pvcreate` labels the disk for LVM; `vgcreate` names the pool and adds the disk to it; `lvcreate` allocates 200 MiB. The three report commands are `pvs`, `vgs`, `lvs` — keep them in muscle memory, they answer almost every question.

### What this lab environment could not do

The capture attempt in this sandbox produced:

```text
  /dev/vgdata/lv1: not found: device not cleared
  Aborting. Failed to wipe start of new LV.
```

Line by line: the logical volume metadata was created, but LVM could not open the new device node to wipe it, because the container has no `udev` to create `/dev/vgdata/lv1`. `lvs` and `vgs` still reported the volume correctly, which is why the failure message is worth reading carefully: LVM got further than it looks. This is a sandbox limitation, not normal behaviour; on a real system or the VM from module 00 the sequence above completes without intervention.

## Files and configuration

| Command | Purpose |
|---|---|
| `pvs`, `vgs`, `lvs` | Report each layer |
| `pvdisplay`, `vgdisplay`, `lvdisplay` | Detail |
| `lvextend -L +100M` | Add space |
| `lvextend -r` | Extend and resize the filesystem |
| `lvreduce -L -100M` | Shrink, offline, dangerous |
| `lvcreate -s -n snap` | Snapshot |
| `/etc/lvm/lvm.conf` | LVM configuration |

## Guided walkthrough

Run this in a VM with a spare disk or two.

1. Create the stack.

   ```bash
   sudo pvcreate /dev/sdb
   sudo vgcreate vgdata /dev/sdb
   sudo lvcreate -L 10G -n lv1 vgdata
   sudo pvs; sudo vgs; sudo lvs
   ```

2. Format and mount.

   ```bash
   sudo mkfs.ext4 /dev/vgdata/lv1
   sudo mkdir -p /srv/data; sudo mount /dev/vgdata/lv1 /srv/data
   ```

3. Grow online in one step.

   ```bash
   sudo lvextend -r -L +5G /dev/vgdata/lv1
   df -h /srv/data
   ```

4. Add a second disk to the group and extend again.

   ```bash
   sudo pvcreate /dev/sdc; sudo vgextend vgdata /dev/sdc
   sudo lvextend -r -L +20G /dev/vgdata/lv1; df -h /srv/data
   ```

5. Shrink carefully: unmount, check, shrink the filesystem, then the volume.

   ```bash
   sudo umount /srv/data
   sudo e2fsck -f /dev/vgdata/lv1
   sudo resize2fs /dev/vgdata/lv1 10G
   sudo lvreduce -L 10G /dev/vgdata/lv1
   ```

## Common mistakes

### Shrinking the volume before the filesystem

Cause: it is one command in LVM terms.

Fix: always shrink the filesystem first, offline, with `e2fsck` before and after. XFS cannot be shrunk at all.

### Snapshots kept as backups

Cause: they look like a copy.

Fix: same pool means the same failure domain. Use them for pre-upgrade minutes, not retention.

### `lvextend` without growing the filesystem

Cause: two steps that look like one.

Fix: `lvextend -r`, or run `resize2fs`/`xfs_growfs` after.

### Pool full and no room for a snapshot

Cause: snapshots need free extents.

Fix: monitor `vgs` free space; keep headroom.

## Security notes

- LVM does not encrypt; layer LUKS below or above it deliberately (lesson 08.09).
- LVM metadata has no integrity protection; someone with write access to the PV owns the volumes.
- A snapshot of an encrypted volume is still encrypted only if LUKS is below it.
- Thin provisioning can be over-allocated, which fails at write time rather than at creation time.

## Who uses this

- System administrators: the default server layout.
- DevOps engineers: preallocated volumes in images.
- Network engineers: appliance storage pools.
- Security practitioners: snapshot data leakage and encryption layering.
- Support staff: "the disk grew but the filesystem did not" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Default install | LVM on servers | LVM on servers |
| `lvm2` package | installed | installed |
| thin provisioning | supported | supported |

## Exercises

**Beginner.** Explain the three LVM layers in one sentence each.

**Intermediate.** Create a volume group, a logical volume, format and mount it, then extend it by 1 GiB in one command.

**Challenge.** Design a 2 TiB layout for a database server using LVM: volumes, sizes, filesystems, snapshot policy and the one operation you would never do online.

## Knowledge check

1. What is a volume group made from?
2. What is an extent?
3. How many steps does growing take, and what are they?
4. Why can a snapshot not be a backup?
5. Which filesystem cannot be shrunk?

## Summary and further reading

LVM pools disks into volume groups and carves logical volumes from them, giving resizing and snapshots. Grow in one step with `-r`; shrink offline and only for ext4.

- `man 8 lvm`, `man 8 pvcreate`, `man 8 lvcreate`, `man 8 lvextend`
- `man 5 lvm.conf`

## Navigation

Previous: [Swap](06-swap.md)
Next: [RAID](08-raid.md)
Module: [Module 08 overview](README.md)
