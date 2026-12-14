# Lab 04: Encrypt a volume with LUKS

| | |
|---|---|
| Module | 08 |
| Time | 30 minutes |
| Environment | VM or container with `cryptsetup` |

## Goal

Encrypt a device, use it, prove the raw device is unreadable, and back up the header.

## Tasks

1. Create a key file and format the device as LUKS2.
2. Show the header version and keyslot count.
3. Open it, format the mapper device, mount it and write a file.
4. Prove the encrypted device contains no readable copy of the file.
5. Back up the header and record its size.
6. Add a passphrase keyslot, remove the key file keyslot, then close and reopen with the passphrase.

## Hints

<details>
<summary>Hint 1</summary>

`cryptsetup luksDump` shows version, keyslots and UUID.

</details>

<details>
<summary>Hint 2</summary>

`strings /dev/sdX | grep secretword` should find nothing.

</details>

<details>
<summary>Hint 3</summary>

`luksRemoveKey` removes the slot the given key opens; keep another slot working first.

</details>

## Verification

```bash
sudo cryptsetup luksDump /dev/sdb | head -6
findmnt -no SOURCE,FSTYPE /mnt/sec
sudo strings -n 8 /dev/sdb | grep -c secretword || echo "not found"
ls -l /root/hdr.bak
```

Expected: LUKS2 header, the mapper mounted, zero matches for the secret, and a 16 MiB header backup.

## Solution

```bash
sudo dd if=/dev/urandom of=/root/luks.key bs=32 count=1 status=none; sudo chmod 400 /root/luks.key
sudo cryptsetup -q luksFormat --type luks2 --key-file /root/luks.key /dev/sdb
sudo cryptsetup luksDump /dev/sdb | head -6
sudo cryptsetup luksOpen --key-file /root/luks.key /dev/sdb secret
sudo mkfs.ext4 /dev/mapper/secret; sudo mkdir -p /mnt/sec; sudo mount /dev/mapper/secret /mnt/sec
echo secretword | sudo tee /mnt/sec/f >/dev/null; sync
sudo strings -n 8 /dev/sdb | grep -c secretword || echo "not found"
sudo cryptsetup luksHeaderBackup /dev/sdb --header-backup-file /root/hdr.bak; ls -l /root/hdr.bak
sudo cryptsetup luksAddKey /dev/sdb
sudo cryptsetup luksRemoveKey /dev/sdb --key-file /root/luks.key
sudo umount /mnt/sec; sudo cryptsetup luksClose secret
```

## Cleanup

```bash
sudo umount /mnt/sec 2>/dev/null; sudo cryptsetup luksClose secret 2>/dev/null
sudo wipefs -a /dev/sdb; sudo rm -f /root/luks.key /root/hdr.bak
```
