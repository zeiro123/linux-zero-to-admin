# Module 08: Storage

Turn raw block devices into reliable, persistent, encrypted storage, and know how to find out what is on a disk.

## Objectives

By the end of this module you can:

- Identify devices, partition them and choose a filesystem deliberately.
- Mount persistently and safely, with options that harden as well as connect.
- Build LVM, RAID and LUKS stacks, and know which layer does what.
- Share storage over NFS, SMB and iSCSI without corrupting it.
- Diagnose the three different failures that all read "no space left on device".

## Prerequisites

- Module 07

## Time

About 18 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [Block devices and device names](01-block-devices-and-device-names.md) | `/dev` naming, udev, UUIDs |
| 02 | [Partitions, MBR and GPT](02-partitions-mbr-and-gpt.md) | tables, alignment, `parted` |
| 03 | [ext4, XFS and Btrfs](03-filesystems-ext4-xfs-btrfs.md) | journaling, growth limits, choice |
| 04 | [mkfs and mount](04-mkfs-and-mount.md) | options, remount, bind mounts |
| 05 | [/etc/fstab and persistent mounts](05-etc-fstab-and-persistent-mounts.md) | six fields, `nofail`, recovery |
| 06 | [Swap](06-swap.md) | files, partitions, swappiness |
| 07 | [LVM](07-lvm.md) | PV, VG, LV, snapshots |
| 08 | [RAID](08-raid.md) | levels, `mdadm`, rebuilds |
| 09 | [LUKS encryption](09-luks-encryption.md) | LUKS2, keyslots, header backup |
| 10 | [NFS](10-nfs.md) | exports, root squash, hangs |
| 11 | [Samba](11-samba.md) | shares, masks, Windows interop |
| 12 | [iSCSI](12-iscsi.md) | targets, CHAP, multipath |
| 13 | [Disk quotas](13-quotas.md) | soft and hard limits, reporting |
| 14 | [SAN, NAS and storage networks](14-san-nas-and-storage-networks.md) | block, file, object |
| 15 | [Disk troubleshooting](15-disk-troubleshooting.md) | inodes, full disks, remounts |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Partition, format and mount](labs/lab-01-partition-and-format.md) | a persistent filesystem by UUID |
| [Lab 02: LVM grow and shrink](labs/lab-02-lvm-grow-and-shrink.md) | online growth and a safe shrink |
| [Lab 03: Watch a RAID rebuild](labs/lab-03-raid-rebuild.md) | redundancy proven by failure |
| [Lab 04: Encrypt a volume](labs/lab-04-encrypt-a-volume.md) | a LUKS2 volume with a header backup |
| [Lab 05: Share with NFS](labs/lab-05-share-with-nfs.md) | an export with root squash proven |

Three of these labs need a real VM rather than a container: LVM needs device nodes, RAID needs the `md` module, and NFS needs two hosts. The lessons say so where it matters.

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 09: Networking](../09-networking/README.md). Feeds projects 03, 09 and 11.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
