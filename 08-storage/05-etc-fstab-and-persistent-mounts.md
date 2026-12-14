---
title: /etc/fstab and persistent mounts
module: 08
lesson: 05
difficulty: intermediate
time: 30 minutes
prerequisites: [08-04]
---

# /etc/fstab and persistent mounts

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.04 |

## What you will be able to do

- Write a correct `fstab` line and explain all six fields.
- Test before rebooting, and know what a bad line does at boot.
- Use UUIDs, labels and systemd mount units appropriately.
- Recover a system that hangs or drops to emergency mode at boot.

## Why it matters

`/etc/fstab` is read at boot, and a wrong entry can stop the machine from reaching a login prompt. Every administrator has broken a boot with a typo here, and the skill is testing before reboot and knowing the recovery path.

## In plain language

One line per filesystem: what to mount, where, what type, with which options, and two legacy fields.

`mount -a` reads it and mounts everything not yet mounted, which is exactly the test you want before rebooting.

## Technically

Six fields: device, mount point, filesystem type, options, dump, pass.

| Field | Notes |
|---|---|
| device | UUID, LABEL, path or `none` |
| mount point | must exist; with spaces, escape as `\040` |
| type | `ext4`, `xfs`, `swap`, `nfs`, `auto` |
| options | `defaults,noatime` and others |
| dump | ignored by modern systems, use 0 |
| pass | fsck order: 0 skip, 1 root, 2 others |

`nofail` makes a missing device non-fatal, which matters for removable and network mounts. Without it, a missing device can drop the boot into emergency mode.

## Diagram

```mermaid
flowchart LR
    F["/etc/fstab"] --> M["mount -a at boot"]
    M --> OK{device present?}
    OK -->|yes| B[Mounted]
    OK -->|no, nofail| C[Ignored]
    OK -->|no| E[Emergency mode]
```

`nofail` is the difference between a warning and an outage.

## Commands

### A correct line, with its UUID

```bash
UUID=$(blkid -s UUID -o value /dev/loop5)
printf 'UUID=%s /mnt/f ext4 defaults,noatime 0 2\n' "$UUID"
mount -a && echo "mount -a ok"
findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS /mnt/f
```

```text
UUID=343850ff-35cc-4be1-85d1-b8ee67ec1d05 /mnt/f ext4 defaults,noatime 0 2
mount -a ok
/dev/loop5 /mnt/f ext4 rw,noatime
```

Line by line: the UUID identifies the filesystem regardless of device name; `0 2` means no dump and second-pass fsck. `mount -a` succeeded, which is the test that proves the line works before a reboot.

### A wrong line, and what it says

```bash
printf 'UUID=deadbeef /mnt/broken ext4 defaults 0 2\n' >> /etc/fstab
mount -a
```

```text
mount: /mnt/broken: can't find UUID=deadbeef.
```

Line by line: the error names the mount point and the missing UUID, which is the diagnostic you want. At boot the same failure without `nofail` means emergency mode, because systemd is waiting for a mount that will never appear.

## Files and configuration

| Item | Purpose |
|---|---|
| `/etc/fstab` | Mount table |
| `/etc/crypttab` | Encrypted volumes to unlock at boot |
| `/run/mount/utab` | Current user mounts, runtime only |
| `systemd-fstab-generator` | Converts fstab into mount units |
| `x-systemd.automount` | Mount on first access |
| `x-systemd.device-timeout=` | How long to wait for a device |

## Guided walkthrough

1. Read your own fstab and identify each field.

   ```bash
   grep -vE '^#|^$' /etc/fstab | head -4
   ```

2. Add a scratch mount with `nofail` and test it.

   ```bash
   sudo truncate -s 64M /tmp/f.img; L=$(sudo losetup -f --show /tmp/f.img); sudo mkfs.ext4 -q "$L"
   U=$(sudo blkid -s UUID -o value "$L"); echo "UUID=$U /mnt/f ext4 defaults,nofail 0 2" | sudo tee -a /etc/fstab
   sudo mount -a && findmnt -no SOURCE,TARGET /mnt/f
   ```

3. Break it on purpose and observe the survival behaviour.

   ```bash
   sudo sed -i 's/^UUID='"$U"'/UUID=deadbeef/' /etc/fstab
   sudo mount -a; echo "exit=$?"
   ```

4. Restore and clean up.

   ```bash
   sudo sed -i '/deadbeef/d' /etc/fstab; sudo umount /mnt/f; sudo losetup -d "$L"; rm -f /tmp/f.img
   ```

## Common mistakes

### Bad fstab line and a reboot straight after

Cause: it looked right.

Fix: always `mount -a` first; it reports the same error the boot would hit.

### Missing device blocks boot

Cause: no `nofail`.

Fix: add `nofail` for anything optional, especially network and removable filesystems.

### Spaces in a mount point break parsing

Cause: fstab is whitespace-separated.

Fix: escape as `\040`, or rename the directory.

### Duplicate entries for the same mount point

Cause: appended rather than replaced.

Fix: one line per mount point; remove the stale one.

## Security notes

- `noexec,nosuid,nodev` in fstab is persistent hardening; setting them at mount time only does not survive.
- A world-writable mount with `suid` allowed is an escalation path.
- Network mounts without `nosuid` trust the server to supply SUID binaries.
- `/etc/fstab` is root-writable configuration: an attacker's edit mounts an attacker filesystem at boot.

## Who uses this

- System administrators: provisioning and recovery.
- DevOps engineers: cloud images and cloud-init fstab edits.
- Network engineers: NFS automounts.
- Security practitioners: persistent hardening and tampering detection.
- Support staff: "it boots to emergency mode after a disk change" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| fsck pass for root | 1 | 1 |
| `nofail` support | yes | yes |
| systemd mount units | generated from fstab | generated from fstab |

## Exercises

**Beginner.** Write an fstab line for a scratch filesystem using its UUID and prove it with `mount -a`.

**Intermediate.** Show, with the real error message, what happens when the UUID does not exist, and what `nofail` changes.

**Challenge.** A server must mount a NAS share at boot but must still boot when the NAS is down. Write the fstab line, the options that make it safe, and the boot behaviour you expect.

## Knowledge check

1. What are the six fstab fields?
2. Which pass number does root use?
3. What does `nofail` change?
4. How do you test an fstab change safely?
5. What happens at boot without `nofail` when the device is absent?

## Summary and further reading

fstab is a six-field mount table read at boot. Use UUIDs, test with `mount -a`, and add `nofail` to anything that might be absent so a missing disk cannot stop the machine.

- `man 5 fstab`, `man 8 mount`, `man 8 systemd-fstab-generator`
- `man 5 crypttab`

## Navigation

Previous: [mkfs and mount](04-mkfs-and-mount.md)
Next: [Swap](06-swap.md)
Module: [Module 08 overview](README.md)
