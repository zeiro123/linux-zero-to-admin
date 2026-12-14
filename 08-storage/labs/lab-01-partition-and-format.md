# Lab 01: Partition, format and mount a new disk

| | |
|---|---|
| Module | 08 |
| Time | 30 minutes |
| Environment | VM with a spare disk, or loop devices (see note) |

## Goal

Take a blank disk to a mounted, persistent filesystem with a stable UUID.

## Note on the environment

Loop devices work for this lab in most containers. Partition device nodes need `udev`, so in a minimal container format the whole loop device instead of a partition and say so in your notes.

## Tasks

1. Identify the new disk and confirm it is empty.
2. Create a GPT table and one partition starting at 1 MiB.
3. Format it with ext4.
4. Mount it and record the options in effect.
5. Add it to `/etc/fstab` by UUID with `nofail`, then prove with `mount -a`.
6. Remount with `noexec` and prove a script will not run from it.

## Hints

<details>
<summary>Hint 1</summary>

`lsblk -f` and `wipefs -n` show what is on a device without changing it.

</details>

<details>
<summary>Hint 2</summary>

`blkid -s UUID -o value DEV` prints just the UUID for your fstab line.

</details>

<details>
<summary>Hint 3</summary>

After `mount -o remount,noexec`, running a script there fails with "Permission denied" even with mode 755.

</details>

## Verification

```bash
sudo parted -s /dev/sdb print | head -6
sudo blkid /dev/sdb1
findmnt -no SOURCE,FSTYPE,OPTIONS /mnt/data
sudo mount -a && echo "fstab ok"
```

Expected: a GPT table with one partition at 1.00MiB, an ext4 UUID, a mounted filesystem, and a successful `mount -a`.

## Solution

```bash
sudo lsblk -f /dev/sdb; sudo wipefs -n /dev/sdb
sudo parted -s /dev/sdb mklabel gpt
sudo parted -s /dev/sdb mkpart primary ext4 1MiB 100%
sudo mkfs.ext4 /dev/sdb1
sudo mkdir -p /mnt/data && sudo mount /dev/sdb1 /mnt/data
U=$(sudo blkid -s UUID -o value /dev/sdb1)
echo "UUID=$U /mnt/data ext4 defaults,noatime,nofail 0 2" | sudo tee -a /etc/fstab
sudo umount /mnt/data && sudo mount -a && findmnt -no SOURCE,OPTIONS /mnt/data
sudo mount -o remount,noexec /mnt/data
printf '#!/bin/sh\necho hi\n' | sudo tee /mnt/data/s.sh >/dev/null; sudo chmod 755 /mnt/data/s.sh; /mnt/data/s.sh
```

## Cleanup

```bash
sudo sed -i '\|/mnt/data|d' /etc/fstab; sudo umount /mnt/data 2>/dev/null
sudo wipefs -a /dev/sdb1 2>/dev/null; sudo parted -s /dev/sdb rm 1
```
