# Module 08 cheat sheet

One page for revision. Every command here is taught in module 08.

## Inspect

```bash
lsblk -f                     lsblk -d -o NAME,SIZE,TRAN,ROTA
blkid                        findmnt                      df -h; df -i
du -xh --max-depth=1 /path   sort -rh
wipefs -n DEV                smartctl -H DEV
```

## Partitions

```bash
parted -s DEV mklabel gpt
parted -s DEV mkpart primary ext4 1MiB 100%
parted -s DEV unit s print
parted -s DEV rm N
sgdisk --verify DEV
```

## Filesystems

```bash
mkfs.ext4 DEV      mkfs.xfs DEV      mkfs.btrfs DEV
tune2fs -l DEV     xfs_info /mnt     xfs_growfs /mnt
resize2fs DEV [size]                  e2fsck -f DEV
```

## Mount and fstab

```bash
mount DEV /mnt        mount -o ro,noexec,nosuid,nodev DEV /mnt
mount -o remount,rw /mnt              mount --bind /a /b
mount -a                              umount /mnt; umount -f; umount -l
findmnt -no SOURCE,FSTYPE,OPTIONS /mnt
# UUID=xxxx /mnt ext4 defaults,noatime,nofail 0 2
```

## Swap

```bash
dd if=/dev/zero of=/swapfile bs=1M count=512 status=none
chmod 600 /swapfile; mkswap /swapfile; swapon /swapfile
swapon --show; free -m; cat /proc/sys/vm/swappiness
```

## LVM

```bash
pvcreate /dev/sdb        vgcreate vgdata /dev/sdb      lvcreate -L 10G -n lv1 vgdata
pvs; vgs; lvs            lvextend -r -L +5G /dev/vgdata/lv1
resize2fs DEV            lvreduce -L 5G DEV            lvcreate -s -L 1G -n snap1 DEV
```

## RAID

```bash
mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
cat /proc/mdstat         mdadm --detail /dev/md0
mdadm /dev/md0 --fail DEV --remove DEV --add DEV
mdadm --detail --scan >> /etc/mdadm/mdadm.conf
```

## Encryption

```bash
cryptsetup luksFormat --type luks2 DEV
cryptsetup luksOpen DEV secret      cryptsetup luksClose secret
cryptsetup luksDump DEV             cryptsetup luksAddKey DEV
cryptsetup luksHeaderBackup DEV --header-backup-file hdr.bak
```

## Network storage

```bash
exportfs -ra; exportfs -v; showmount -e HOST
mount -t nfs -o soft,timeo=50 HOST:/srv/share /mnt/share
testparm -s; smbclient -L localhost -N; pdbedit -L
iscsiadm -m discovery -t sendtargets -p HOST; iscsiadm -m node --login
```

## Quotas and faults

```bash
tune2fs -O quota DEV        quotaon -v /mnt      setquota -u USER 1024 2048 0 0 /mnt
repquota -u /mnt            xfs_quota -x -c 'report -h' /mnt
lsof +L1                    dmesg -T | tail
```
