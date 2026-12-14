# Lab 02: Build LVM and grow a filesystem online

| | |
|---|---|
| Module | 08 |
| Time | 35 minutes |
| Environment | VM with two spare disks or four loop devices |

## Goal

Build a volume group, create a logical volume, grow it online, and shrink it safely.

## Note on the environment

LVM needs device nodes created by `udev`. In a minimal container `lvcreate` fails with "device not cleared", so run this lab in the module 00 VM.

## Tasks

1. Create a physical volume and a volume group on the first disk.
2. Create a 2 GiB logical volume, format it ext4 and mount it.
3. Grow it by 1 GiB in one command and prove the filesystem grew.
4. Add the second disk to the group and extend again.
5. Shrink the logical volume to 2 GiB safely, in the right order.
6. Create a snapshot, change a file in the original, and mount the snapshot to show the old content.

## Hints

<details>
<summary>Hint 1</summary>

`lvextend -r` grows the volume and the filesystem together.

</details>

<details>
<summary>Hint 2</summary>

Shrinking requires unmounting, `e2fsck -f`, then `resize2fs` smaller, then `lvreduce`.

</details>

<details>
<summary>Hint 3</summary>

A snapshot mounts read-only by default; mount it read-write only if you intend to diverge.

</details>

## Verification

```bash
sudo pvs; sudo vgs; sudo lvs
df -h /srv/data
sudo lvs -o lv_name,lv_attr,lv_size
```

Expected: the volume group lists both disks, the logical volume shows the final size, and the snapshot has attribute starting with `s`.

## Solution

```bash
sudo pvcreate /dev/sdb; sudo vgcreate vgdata /dev/sdb
sudo lvcreate -L 2G -n lv1 vgdata
sudo mkfs.ext4 /dev/vgdata/lv1; sudo mkdir -p /srv/data; sudo mount /dev/vgdata/lv1 /srv/data
sudo lvextend -r -L +1G /dev/vgdata/lv1; df -h /srv/data
sudo pvcreate /dev/sdc; sudo vgextend vgdata /dev/sdc
sudo lvextend -r -L +1G /dev/vgdata/lv1; df -h /srv/data
sudo umount /srv/data; sudo e2fsck -f /dev/vgdata/lv1; sudo resize2fs /dev/vgdata/lv1 2G
sudo lvreduce -L 2G /dev/vgdata/lv1
sudo mount /dev/vgdata/lv1 /srv/data
echo original | sudo tee /srv/data/f
sudo lvcreate -s -L 512M -n snap1 /dev/vgdata/lv1
sudo sh -c 'echo changed > /srv/data/f'
sudo mkdir -p /mnt/snap && sudo mount -o ro /dev/vgdata/snap1 /mnt/snap && cat /mnt/snap/f
```

## Cleanup

```bash
sudo umount /mnt/snap /srv/data 2>/dev/null
sudo lvremove -y /dev/vgdata/snap1 /dev/vgdata/lv1; sudo vgremove -y vgdata; sudo pvremove /dev/sdb /dev/sdc
```
