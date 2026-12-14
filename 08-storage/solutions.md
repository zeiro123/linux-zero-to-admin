# Module 08 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `lsblk -f` shows name, size, filesystem, UUID and mount point per device.

**2.** MBR allows four primary partitions; the GPT backup header is in the last sector of the disk.

**3.** Ownership plus mode `640`, and the mount must not override it with ACLs or a foreign UID mapping.

**4.** `blkid -s UUID -o value DEV`, then `UUID=<value> /mount ext4 defaults 0 2`.

**5.** Swap contains whatever was in memory, so a readable swap file leaks keys and passwords.

## Intermediate

**6.** `parted -s DEV unit s print` shows the start sector; on a 512-byte-sector disk, 1 MiB is sector 2048.

**7.** Bytes: `df -h` shows 100 percent, `dd` fails. Inodes: `df -i` shows 100 percent while `df -h` shows free space.

**8.** Without `nofail` a missing device can drop the boot to emergency mode; with `nofail` it is skipped with a warning.

**9.** `luksFormat`, `luksOpen`, `mkfs` on the mapper, `strings` on the raw device finds nothing, `luksHeaderBackup` writes a 16 MiB file.

**10.** `root_squash` maps the client's root to `nobody`, so a file created as root from the client appears owned by `nobody` on the server.

## Challenge

**11.** Boot to a rescue target, remove or fix the fstab entry, run `mount -a` to confirm, then add `nofail` to optional mounts and document the change.

**12.** LUKS on the raw disks (or on the array), then RAID across the encrypted devices for mirroring, then LVM on the array for flexibility, then the filesystem. Encrypting below the array protects each physical disk at rest; mirroring above encryption keeps the redundancy meaningful.

**13.** Read `dmesg` for the filesystem error, check `smartctl`, take a snapshot or backup if possible, unmount and `fsck`/`xfs_repair`, remount, then replace the failing hardware and add SMART monitoring.

**14.** NFS gives a shared filesystem with locking but adds latency and depends on the server being up; iSCSI gives a block device that needs a cluster filesystem to share safely. For two nodes, NFS is simpler unless the application needs raw block access.

## Quiz answers

1. The first disk in discovery order.
2. `/dev/nvme0n1p1`, controller, namespace, partition.
3. `udev`.
4. Discovery order changes with hardware and drivers.
5. A UUID or label.
6. 1 MiB.
7. It maps the disk but does not format it.
8. `wipefs -n`.
9. XFS.
10. Btrfs.
11. Filesystem and volume must both be grown.
12. `noexec`.
13. Files already there are hidden.
14. A mount of an existing directory at a second location.
15. Six.
16. `nofail`.
17. Below the filesystem, exposing a mapper device.
18. Because a corrupted header loses the master key, and the data with it.
19. `root_squash` maps the client's root to `nobody`.
20. The bytes are full, or the inodes are full.
