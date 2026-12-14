---
title: LUKS encryption
module: 08
lesson: 09
difficulty: advanced
time: 35 minutes
prerequisites: [08-08]
---

# LUKS encryption

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 08.08 |

## What you will be able to do

- Create a LUKS2 container and unlock it with a key file.
- Explain what the header contains and why losing it loses the data.
- Back up the header before you need it.
- Choose between passphrase, key file and TPM unlocking.

## Why it matters

Encryption is the only control that protects data on a disk that leaves your control: a stolen laptop, a decommissioned server, a returned cloud volume. It is also unforgiving: a lost header means unrecoverable data, and there is no support line.

## In plain language

LUKS stores a header with keyslots. Your passphrase or key file unlocks a keyslot, which yields the master key that decrypts the data.

Change the passphrase and you rewrite a keyslot; the master key, and therefore the data, is untouched.

## Technically

LUKS2 is the current format. The header holds the keyslots (up to 32), the master key digest, and metadata in JSON. Each keyslot holds the master key encrypted with a key derived from a passphrase (Argon2id by default).

The device mapper layer exposes a decrypted block device, `/dev/mapper/<name>`, which you then format with a normal filesystem. LUKS is below the filesystem, so the filesystem is unaware of it.

`cryptsetup luksHeaderBackup` copies the header including keyslots; without it, a corrupted header means total data loss even with the passphrase.

## Diagram

```mermaid
flowchart LR
    P[Passphrase or keyfile] --> K[Keyslot in header]
    K --> M[Master key]
    M --> D[Decrypted /dev/mapper/secret]
    D --> F[Filesystem]
```

The header is the single point of failure and of recovery.

## Commands

### Creating and opening a LUKS2 volume

```bash
cryptsetup -q luksFormat --type luks2 --batch-mode --key-file /tmp/keyfile /dev/loop5
cryptsetup luksDump /dev/loop5 | head -8
```

```text
LUKS header information
Version:       	2
Epoch:         	3
Metadata area: 	16384 [bytes]
Keyslots area: 	16744448 [bytes]
UUID:          	35c53cbe-39c9-40d0-8f89-19cefbf81248
Label:         	(no label)
Subsystem:     	(no label)
```

Line by line: `--batch-mode` suppresses the interactive confirmation, which is why a key file is used here; the dump shows the format version, the metadata and keyslot areas, and the UUID you would use in `/etc/crypttab`. `Epoch` increments on header changes.

### Using it

```bash
cryptsetup -q luksOpen --key-file /tmp/keyfile /dev/loop5 secret
mkfs.ext4 -q /dev/mapper/secret
mount /dev/mapper/secret /mnt/sec && df -h /mnt/sec | tail -1
```

```text
/dev/mapper/secret  101M  152K   93M   1% /mnt/sec
```

Line by line: opening creates `/dev/mapper/secret`, which is a decrypted view of the same blocks; the filesystem is created on the mapper device, never on the encrypted device. The mount then behaves like any other.

### Backing up the header

```bash
cryptsetup luksHeaderBackup /dev/loop5 --header-backup-file /tmp/hdr.bak
ls -l /tmp/hdr.bak | awk '{print $5, $9}'
```

```text
16777216 /tmp/hdr.bak
```

Line by line: the backup is 16 MiB for this volume, matching the metadata plus keyslot area. Store it somewhere other than the disk it protects: a header backup on the same stolen laptop is useless.

## Files and configuration

| Command | Purpose |
|---|---|
| `luksFormat` | Create the header |
| `luksOpen` / `luksClose` | Map or unmap |
| `luksAddKey` | Add a keyslot |
| `luksChangeKey` | Replace a passphrase |
| `luksHeaderBackup` / `--restore` | Save or restore the header |
| `/etc/crypttab` | Unlock at boot |
| `/etc/fstab` | Mount the mapper device |

## Guided walkthrough

1. Create a key file and format.

   ```bash
   sudo dd if=/dev/urandom of=/root/luks.key bs=32 count=1 status=none; sudo chmod 400 /root/luks.key
   sudo cryptsetup -q luksFormat --type luks2 --key-file /root/luks.key /dev/sdb
   ```

2. Open, format, mount, write.

   ```bash
   sudo cryptsetup luksOpen --key-file /root/luks.key /dev/sdb secret
   sudo mkfs.ext4 /dev/mapper/secret
   sudo mount /dev/mapper/secret /mnt/sec; echo encrypted > /mnt/sec/f
   ```

3. Prove the raw device reveals nothing.

   ```bash
   sudo blkid /dev/sdb; sudo strings -n 8 /dev/sdb | head -3
   ```

4. Add a passphrase slot, then remove the key file slot.

   ```bash
   sudo cryptsetup luksAddKey /dev/sdb
   sudo cryptsetup luksRemoveKey /dev/sdb --key-file /root/luks.key
   ```

5. Unmount and close.

   ```bash
   sudo umount /mnt/sec; sudo cryptsetup luksClose secret
   ```

## Common mistakes

### Header lost or overwritten

Cause: no backup, or the header was wiped to "reuse" the disk.

Fix: `luksHeaderBackup` at creation, stored separately; after the fact there is no recovery.

### `luksFormat` run on a device with a filesystem

Cause: it is not obviously destructive.

Fix: it is entirely destructive. Verify the device with `lsblk` and `blkid` first.

### Key file readable by others

Cause: 0644 by default.

Fix: `chmod 400`, owned by root, ideally on an encrypted root.

### Unlock at boot fails

Cause: `/etc/crypttab` names the wrong UUID or key path.

Fix: check `cryptsetup luksUUID`, and that the key file is present in the initramfs.

## Security notes

- Full-disk encryption protects data at rest only; once unlocked, the data is readable by root.
- Keep at least one keyslot separate from the boot chain, or a broken TPM means a bricked volume.
- A key file on the same disk defeats the purpose; escrow it elsewhere.
- Memory can be dumped while unlocked; suspend-to-disk writes keys to swap unless swap is encrypted.

## Who uses this

- System administrators: laptops and decommissioning.
- DevOps engineers: encrypted volumes in cloud and on-premise.
- Network engineers: appliance storage.
- Security practitioners: data-at-rest compliance evidence.
- Support staff: "the disk will not open" is a header or key question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `cryptsetup` | `cryptsetup` |
| Boot unlock | initramfs prompt | `plymouth` prompt |
| TPM support | `systemd-cryptenroll` | `systemd-cryptenroll`, Clevis |

## Exercises

**Beginner.** Create a LUKS2 container with a key file and show the header version and keyslot count.

**Intermediate.** Prove that the encrypted device contains no readable strings, then mount it and read the file.

**Challenge.** Design unlocking for 200 servers: what unlocks automatically, what needs a human, how keys are escrowed, and what happens when the TPM fails.

## Knowledge check

1. What does the LUKS header contain?
2. What does `/dev/mapper/secret` represent?
3. Why must the header be backed up?
4. Where should the backup be stored?
5. What does changing a passphrase actually change?

## Summary and further reading

LUKS encrypts below the filesystem and exposes a mapper device. The header is everything: back it up, keep keys separate, and remember encryption stops at the point of unlock.

- `man 8 cryptsetup`, `man 5 crypttab`
- `man 1 systemd-cryptenroll`

## Navigation

Previous: [RAID](08-raid.md)
Next: [NFS](10-nfs.md)
Module: [Module 08 overview](README.md)
