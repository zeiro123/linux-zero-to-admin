---
title: Disk quotas
module: 08
lesson: 13
difficulty: intermediate
time: 25 minutes
prerequisites: [08-12]
---

# Disk quotas

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 08.12 |

## What you will be able to do

- Enable user and group quotas on ext4 and XFS.
- Set soft and hard limits and explain grace periods.
- Report usage per user and find who is over.
- Choose between quotas, project quotas and directory quotas.

## Why it matters

One user filling a shared filesystem takes down every service that writes to it. Quotas turn that into one user's problem, and the reporting gives you the number you need before the disk fills.

## In plain language

A quota is a limit per user or group: how much space and how many files.

Soft limits allow temporary overshoot during a grace period; hard limits refuse immediately.

## Technically

ext4 supports the internal quota feature (`tune2fs -O quota`), which is the modern approach; the older external quota files (`aquota.user`) are deprecated and produce the warning captured below.

XFS has its own quota implementation, enabled at mount with `uquota`/`gquota`, and supports project quotas for directory trees independent of users.

## Diagram

```mermaid
flowchart LR
    U[User writes] --> C{Under hard limit?}
    C -->|yes| W[Write succeeds]
    C -->|no| R[EDQUOT, refused]
    U --> S{Under soft limit?}
    S -->|no, in grace| G[Allowed until grace expires]
```

Soft limits warn; hard limits stop.

## Commands

### Enabling on ext4

```bash
mount -o usrquota,grpquota /dev/loop5 /mnt/lv
quotacheck -cum /mnt/lv
quotaon -v /mnt/lv
```

```text
rw,relatime,quota,usrquota,grpquota
quotacheck: Your kernel probably supports ext4 quota feature but you are using external quota files. Please switch your filesystem to use ext4 quota feature as external quota files on ext4 are deprecated. You can enable the feature by unmounting the file system and running 'tune2fs -O quota <device>'.
quotaon: cannot find /mnt/lv/aquota.group on /dev/loop5 [/mnt/lv]
/dev/loop5 [/mnt/lv]: user quotas turned on
```

Line by line: the mount options show `quota` was enabled by the kernel as well as the two explicit flags. `quotacheck` warns that external quota files are deprecated on ext4 and names the fix: `tune2fs -O quota`. `quotaon` then reports that the group file is missing while user quotas came on, which is exactly what the warning predicted.

### Limits and reporting

```bash
setquota -u nobody 10240 12288 0 0 /mnt/lv && echo "setquota ok"
repquota -u /mnt/lv | head -5
```

```text
setquota ok
*** Report for user quotas on device /dev/loop5
Block grace time: 7days; Inode grace time: 7days
                        Block limits                File limits
User            used    soft    hard  grace    used  soft    hard  grace
----------------------------------------------------------------------
```

Line by line: `setquota -u user soft hard inode-soft inode-hard`. Here the user is limited to 10240 KiB soft and 12288 KiB hard with no inode limit. `repquota` prints the report header; no rows appear because the accounted user has written nothing on this filesystem.

## Files and configuration

| Item | Purpose |
|---|---|
| `usrquota`, `grpquota` | Mount options |
| `tune2fs -O quota` | Enable internal quotas on ext4 |
| `xfs_quota` | XFS quota tool |
| `/etc/fstab` | Persistent quota options |
| `repquota`, `xfs_quota report` | Reporting |
| `edquota` | Interactive editing |

## Guided walkthrough

1. Enable quotas properly on ext4.

   ```bash
   sudo umount /mnt/lv 2>/dev/null
   sudo tune2fs -O quota /dev/loop5
   sudo mount -o usrquota,grpquota /dev/loop5 /mnt/lv
   sudo quotaon -v /mnt/lv
   ```

2. Set a small hard limit and exceed it.

   ```bash
   sudo setquota -u nobody 1024 2048 0 0 /mnt/lv
   sudo -u nobody dd if=/dev/zero of=/mnt/lv/big bs=1M count=4 2>&1 | tail -2
   ```

3. Report.

   ```bash
   sudo repquota -u /mnt/lv | head -8
   ```

4. On XFS, use the same idea with different tools.

   ```bash
   sudo mount -o uquota /dev/loop6 /mnt/x1 2>/dev/null && sudo xfs_quota -x -c 'report -h' /mnt/x1 | head -5
   ```

## Common mistakes

### Quotas enabled but no accounting

Cause: `quotaon` never run, or the filesystem remounted without quota options.

Fix: check `findmnt -no OPTIONS`, then `quotaon -v`.

### External quota files on ext4

Cause: following older documentation.

Fix: `tune2fs -O quota`, which is what the `quotacheck` warning says.

### Limits not enforced for root

Cause: root is exempt by default.

Fix: use project quotas, or a different mechanism entirely.

### Directory-level limits expected

Cause: user quotas were enabled instead.

Fix: XFS project quotas support directory trees.

## Security notes

- Quotas limit denial of service by a single account; they are a resilience control, not a security boundary.
- `repquota` exposes per-user usage, which is personal data in some jurisdictions.
- A hard limit reached returns `EDQUOT`, which applications often report as an unhelpful I/O error.
- Without quotas, one compromised account can fill the disk and stop logging.

## Who uses this

- System administrators: shared filesystems and home directories.
- DevOps engineers: per-tenant limits.
- Network engineers: appliance user areas.
- Security practitioners: quota exhaustion as an attack.
- Support staff: "the disk is full again" needs a per-user answer.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Quota package | `quota` | `quota` |
| ext4 default | external files, deprecated | internal feature common |
| XFS tooling | `xfsprogs` | `xfsprogs` |

## Exercises

**Beginner.** Explain soft versus hard limits and the grace period.

**Intermediate.** Enable user quotas, set a 2 MiB hard limit, exceed it and read the error.

**Challenge.** Design quotas for a shared web hosting filesystem: per-user and per-site limits, inode limits, grace policy and alerting.

## Knowledge check

1. What is a soft limit?
2. What is a hard limit?
3. What replaced external quota files on ext4?
4. Which tool reports usage?
5. Why are root's writes not limited?

## Summary and further reading

Quotas bound one account's consumption on a shared filesystem. Prefer the internal ext4 quota feature, remember XFS has its own tools and project quotas, and report regularly.

- `man 8 setquota`, `man 8 repquota`, `man 8 xfs_quota`
- `man 8 tune2fs`

## Navigation

Previous: [iSCSI](12-iscsi.md)
Next: [SAN, NAS and storage networks](14-san-nas-and-storage-networks.md)
Module: [Module 08 overview](README.md)
