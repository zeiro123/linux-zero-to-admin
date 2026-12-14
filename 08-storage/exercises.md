# Module 08 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Show every block device with its filesystem type and mount point.
2. State how many primary partitions MBR allows and where the GPT backup header lives.
3. Convert `rw-r-----` requirements into a mount-independent statement about ownership and mode.
4. Show the UUID of a filesystem and the fstab line that would use it.
5. Explain why a swap file must be mode 600.

## Intermediate

6. Create a GPT table with two aligned partitions and prove the alignment in sectors.
7. Show the difference between inode exhaustion and byte exhaustion with two commands each.
8. Write a fstab line with `nofail` and prove the difference in behaviour when the device is absent.
9. Create a LUKS2 volume, prove the raw device is unreadable, and back up the header.
10. Explain what `root_squash` does and show the effect on a created file.

## Challenge

11. A server boots to emergency mode after a disk was removed. Write the diagnosis order, the immediate recovery, and the permanent fix.
12. Design storage for a database server that must survive one disk failure and be encrypted at rest, using LVM, RAID and LUKS together, in the right order from the bottom up.
13. A filesystem remounted read-only at 03:00 on a production host. Write the investigation, the safe recovery, and the prevention.
14. Compare NFS and iSCSI for a two-node application that needs shared storage, and state which failure mode you would rather have.
