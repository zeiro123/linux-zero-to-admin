---
title: RAID
module: 08
lesson: 08
difficulty: intermediate
time: 35 minutes
prerequisites: [08-07]
---

# RAID

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 08.07 |

## What you will be able to do

- Compare RAID 0, 1, 5, 6 and 10 on space, speed and failure tolerance.
- Create a software array with `mdadm` and monitor its state.
- Explain rebuild behaviour and degraded-mode risk.
- State why RAID is not a backup in one sentence.

## Why it matters

RAID turns several disks into one device that survives a disk failure. It does not survive deletion, corruption or a controller failure, and treating it as backup is how organisations lose data with hardware that was "protected".

Software RAID is also the cheapest way to get redundancy on two disks, which is every small server.

## In plain language

RAID writes the same data to more than one disk, or splits it across disks with extra parity information.

If a disk dies, the array keeps working; you replace the disk and it rebuilds.

## Technically

| Level | Minimum disks | Space | Survives | Notes |
|---|---|---|---|---|
| 0 | 2 | 100% | no failure | speed only |
| 1 | 2 | 50% | one disk | mirror, simplest |
| 5 | 3 | n-1 | one disk | parity, write penalty |
| 6 | 4 | n-2 | two disks | double parity |
| 10 | 4 | 50% | one per mirror | fast, expensive |

Linux software RAID is `mdadm`, with arrays as `/dev/md0`, state in `/proc/mdstat`, and monitoring through the array's own event mechanism or `mdadm --monitor`.

## Diagram

```mermaid
flowchart LR
    D[Data write] --> M{Level}
    M -->|RAID 1| A[Disk A copy]
    M --> B[Disk B copy]
    M -->|RAID 5| P[Disk 1 data]
    M --> Q[Disk 2 data]
    M --> R[Disk 3 parity]
```

Mirrors duplicate; parity reconstructs.

## Commands

### Creating an array

```bash
mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
cat /proc/mdstat
```

Line by line: this is the command shape taught in the lab. In this sandbox the kernel has no `md_mod` module, so the real output was:

```text
modprobe: FATAL: Module md_mod not found in directory /lib/modules/6.18.58.1-microsoft-standard-WSL2
mdadm: Can't load kernel module md_mod
mdadm: init md module parameters fail
```

Line by line: the WSL kernel does not ship the md driver, so no array can be created here. The commands in this lesson are therefore taught from their documented interface and must be practised in the VM from module 00; the RAID lab is written for that environment, not for this container.

### Once it exists

```bash
cat /proc/mdstat
mdadm --detail /dev/md0
mdadm --monitor --mail=root --delay=300 /dev/md0
```

Line by line: `/proc/mdstat` shows state and rebuild progress in one glance; `--detail` lists members, roles and the UUID; `--monitor` is what turns a silent disk failure into an alert.

## Files and configuration

| Path | Purpose |
|---|---|
| `/proc/mdstat` | Array state and progress |
| `/etc/mdadm/mdadm.conf` | Array definitions, Debian |
| `/etc/mdadm.conf` | Array definitions, RHEL |
| `mdadm --assemble --scan` | Rebuild the array at boot |
| `mdadm --add` | Insert a replacement disk |
| `mdadm --fail` / `--remove` | Take a disk out |

## Guided walkthrough

In a VM with two spare disks or loop devices:

1. Create a mirror and read its state.

   ```bash
   sudo mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
   cat /proc/mdstat
   ```

2. Format, mount and store something.

   ```bash
   sudo mkfs.ext4 /dev/md0; sudo mount /dev/md0 /mnt/raid; echo test | sudo tee /mnt/raid/f
   ```

3. Fail a disk and watch the array stay usable.

   ```bash
   sudo mdadm /dev/md0 --fail /dev/sdc
   cat /proc/mdstat; cat /mnt/raid/f
   ```

4. Replace and rebuild.

   ```bash
   sudo mdadm /dev/md0 --remove /dev/sdc --add /dev/sdc
   cat /proc/mdstat
   ```

## Common mistakes

### Array not assembled after reboot

Cause: assembly configuration was not written.

Fix: `mdadm --detail --scan >> /etc/mdadm/mdadm.conf`, and regenerate the initramfs.

### RAID 5 on large disks with a long rebuild

Cause: parity rebuilds are slow and the array is degraded throughout.

Fix: consider RAID 6 or RAID 10 for large disks; monitor and replace promptly.

### Two disks failed and the data is gone

Cause: RAID 5 survives one failure.

Fix: RAID is not backup; keep an independent copy.

### Write cache claims on consumer disks

Cause: the disk lies about flushing.

Fix: use disks with power-loss protection for parity RAID, or accept the risk knowingly.

## Security notes

- RAID does not encrypt; combine with LUKS if the data must be at rest protected.
- A degraded array is a window where a second failure loses everything.
- Bit rot is not corrected by RAID 1 without scrub; schedule scrubs.
- Removing a disk from an array leaves readable fragments; wipe members before disposal.

## Who uses this

- System administrators: redundancy on small servers.
- DevOps engineers: cloud volumes already replicate; RAID is often redundant there.
- Network engineers: appliance storage.
- Security practitioners: data destruction and degraded-state risk.
- Support staff: "one disk failed" is a monitoring question first.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Config | `/etc/mdadm/mdadm.conf` | `/etc/mdadm.conf` |
| Initramfs | `update-initramfs -u` | `dracut --force` |
| Package | `mdadm` | `mdadm` |

## Exercises

**Beginner.** State the minimum disks and usable space for RAID 1, 5 and 10.

**Intermediate.** In a VM, create a mirror, fail one disk, prove the array still serves data, then rebuild.

**Challenge.** Choose a RAID level for a 4-disk database server whose priority is write latency, and justify the loss of capacity.

## Knowledge check

1. What does RAID 5 survive?
2. How much space does RAID 10 give from four disks?
3. What shows array state?
4. Why is RAID not a backup?
5. What must be written so an array assembles at boot?

## Summary and further reading

RAID buys availability, not safety: mirrors and parity survive disk failures, nothing survives deletion. Monitor with `mdstat`, write the assembly config, and keep a real backup.

- `man 8 mdadm`, `man 4 md`
- `man 5 mdadm.conf`

## Navigation

Previous: [LVM](07-lvm.md)
Next: [LUKS encryption](09-luks-encryption.md)
Module: [Module 08 overview](README.md)
