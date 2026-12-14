# Lab 03: Watch a RAID array rebuild

| | |
|---|---|
| Module | 08 |
| Time | 30 minutes |
| Environment | VM or physical host with the `md_mod` kernel module |

## Goal

Create a mirror, lose a disk, prove the data survives, and watch a rebuild complete.

## Note on the environment

The WSL kernel used for other captures has no `md_mod`, so this lab must run in a VM. Do not report a rebuild you did not observe.

## Tasks

1. Create a two-disk RAID 1 array and show its state.
2. Format, mount and write a file.
3. Fail one member and prove the file is still readable.
4. Record the state string for the degraded array.
5. Remove, re-add and watch the rebuild percentage change.
6. State how long the rebuild took and what the array could not survive during it.

## Hints

<details>
<summary>Hint 1</summary>

`cat /proc/mdstat` shows `[U_]` for a degraded two-disk mirror and `[UU]` when healthy.

</details>

<details>
<summary>Hint 2</summary>

`mdadm /dev/md0 --fail DEV` then `--remove DEV` then `--add DEV` triggers the rebuild.

</details>

<details>
<summary>Hint 3</summary>

The rebuild progress appears as a percentage in `/proc/mdstat` while it runs.

</details>

## Verification

```bash
cat /proc/mdstat
sudo mdadm --detail /dev/md0 | grep -E 'State|Raid Devices|Active Devices'
cat /mnt/raid/f
```

Expected: after the rebuild, `[UU]`, `Active Devices: 2`, and the file content intact.

## Solution

```bash
sudo mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
cat /proc/mdstat
sudo mkfs.ext4 /dev/md0; sudo mkdir -p /mnt/raid; sudo mount /dev/md0 /mnt/raid
echo survives | sudo tee /mnt/raid/f
sudo mdadm /dev/md0 --fail /dev/sdc
cat /proc/mdstat; cat /mnt/raid/f
sudo mdadm /dev/md0 --remove /dev/sdc; sudo mdadm /dev/md0 --add /dev/sdc
watch -n2 cat /proc/mdstat     # until [UU]
sudo mdadm --detail --scan | sudo tee -a /etc/mdadm/mdadm.conf
```

## Cleanup

```bash
sudo umount /mnt/raid; sudo mdadm --stop /dev/md0; sudo mdadm --zero-superblock /dev/sdb /dev/sdc
```
