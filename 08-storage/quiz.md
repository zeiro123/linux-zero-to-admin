# Module 08 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: devices and partitions

1. What does the first letter of `/dev/sda` indicate?
2. What is the naming pattern for a partition on an NVMe disk?
3. What creates `/dev/disk/by-uuid`?
4. Why do device names change between boots?
5. What should `/etc/fstab` use instead of a device name?
6. Where does a GPT partition typically start, and why?
7. What does `mkpart` do that `mkfs` does not?
8. Which tool shows filesystem signatures without removing them?

## Section 2: filesystems and mounts

9. Which of ext4, XFS and Btrfs cannot shrink?
10. Which one provides snapshots natively?
11. When growing a filesystem on an LVM volume, what two things must be grown?
12. Which mount option prevents execution of binaries?
13. What happens to files already present in a directory you mount over?
14. What is a bind mount?
15. How many fields does an fstab line have?
16. Which option stops a missing device from blocking boot?

## Section 3: encryption, sharing and faults

17. Where does LUKS sit relative to the filesystem?
18. Why must a LUKS header be backed up?
19. What does `root_squash` do on an NFS export?
20. What are the two ways a filesystem runs out of space?
