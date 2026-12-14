# Lab 05: Share a directory with NFS

| | |
|---|---|
| Module | 08 |
| Time | 30 minutes |
| Environment | Two VMs on the same network |

## Goal

Export a directory from one VM and mount it from the other, with permissions proven.

## Note on the environment

This needs two hosts and the NFS kernel module; the container used for other captures has neither. Record what you actually observed.

## Tasks

1. On the server, create `/srv/share` and export it to the client subnet read-write.
2. Re-export and list the exports.
3. On the client, mount it and confirm the options.
4. As a non-root user, create a file and check the ownership seen on the server.
5. Prove that root on the client is squashed.
6. Unmount cleanly and remove the export.

## Hints

<details>
<summary>Hint 1</summary>

`exportfs -ra` re-reads `/etc/exports`; `exportfs -v` shows what is exported.

</details>

<details>
<summary>Hint 2</summary>

`sudo -u nobody touch /mnt/share/x` then `ls -ln` on the server shows the numeric owner.

</details>

<details>
<summary>Hint 3</summary>

With `root_squash`, a root-owned file created from the client appears owned by `nobody` on the server.

</details>

## Verification

```bash
sudo exportfs -v
findmnt -no SOURCE,FSTYPE,OPTIONS /mnt/share
ls -ln /mnt/share
```

Expected: the export line with the client network, an nfs mount, and numeric ownership matching the client's UIDs.

## Solution

```bash
# server
sudo apt install -y nfs-kernel-server
sudo mkdir -p /srv/share && sudo chmod 777 /srv/share
echo '/srv/share 192.168.56.0/24(rw,sync,no_subtree_check,root_squash)' | sudo tee /etc/exports
sudo exportfs -ra; sudo exportfs -v
# client
sudo apt install -y nfs-common
sudo mkdir -p /mnt/share
sudo mount -t nfs 192.168.56.10:/srv/share /mnt/share
sudo -u nobody touch /mnt/share/fromnobody; ls -ln /mnt/share
sudo touch /mnt/share/fromroot; ls -ln /mnt/share
```

## Cleanup

```bash
sudo umount /mnt/share; sudo sed -i '/srv\/share/d' /etc/exports; sudo exportfs -ra; sudo rmdir /srv/share
```
