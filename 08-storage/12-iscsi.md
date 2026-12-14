---
title: iSCSI
module: 08
lesson: 12
difficulty: advanced
time: 30 minutes
prerequisites: [08-11]
---

# iSCSI

| | |
|---|---|
| Difficulty | Advanced |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.11 |

## What you will be able to do

- Explain block-level sharing and how it differs from NFS or SMB.
- Discover, log in to and use an iSCSI target.
- Configure CHAP authentication and multipath awareness.
- State when block-level sharing is the wrong choice.

## Why it matters

iSCSI presents a remote disk as a local block device, which is what databases and clusters need. It is also the fastest way to corrupt data: two hosts mounting the same block device without a cluster filesystem will destroy it.

## In plain language

A target exports a block device over TCP. An initiator logs in and sees a new local disk, `/dev/sdc` for example.

The filesystem on it is created and mounted by the client, unaware that the disk is remote.

## Technically

The target is defined in `/etc/target/support` style tooling on modern systems, or `tgtadm`/`LIO`. The initiator uses `iscsiadm` and stores discovery and session records under `/etc/iscsi`.

CHAP is the authentication mechanism: a shared secret, optionally mutual. Multipath uses `multipathd` to present one device for several paths to the same LUN.

## Diagram

```mermaid
flowchart LR
    T[Target LUN] --> N[TCP 3260]
    N --> I[initiator]
    I --> B["/dev/sdc on client"]
    B --> F[Filesystem created by client]
```

The client owns the filesystem; the server only supplies blocks.

## Commands

### Initiator side

```bash
sudo iscsiadm -m discovery -t sendtargets -p 192.168.56.10
sudo iscsiadm -m node --login
lsblk
```

Line by line: discovery lists targets the server offers; `--login` establishes the session; `lsblk` then shows the LUN as a local disk. `iscsiadm -m session` lists active sessions.

### Persistent

```bash
sudo iscsiadm -m node -o update -n node.startup -v automatic
```

Line by line: sets the node to log in at boot; without it the disk disappears after a reboot and anything mounted from it hangs.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/iscsi/initiatorname.iscsi` | Client IQN |
| `/etc/iscsi/iscsid.conf` | CHAP and session defaults |
| `/etc/iscsi/nodes/` | Discovered targets |
| `/dev/disk/by-path/` | Stable path names including iSCSI |
| `/etc/multipath.conf` | Multipath configuration |

## Guided walkthrough

Not executed here: no iSCSI tools in the sandbox, and this needs two VMs.

1. On the target, export a block device.

   ```bash
   sudo apt install targetcli-fb
   sudo targetcli /backstores/block create disk1 /dev/sdb
   sudo targetcli /iscsi create iqn.2026-01.example:storage
   sudo targetcli /iscsi/iqn.2026-01.example:storage/tpg1/luns create /backstores/block/disk1
   ```

2. On the initiator, discover and log in.

   ```bash
   sudo apt install open-iscsi
   sudo iscsiadm -m discovery -t sendtargets -p 192.168.56.10
   sudo iscsiadm -m node --login; lsblk
   ```

3. Format and mount, then prove the path.

   ```bash
   sudo mkfs.ext4 /dev/sdc; sudo mount /dev/sdc /mnt/lun
   ls -l /dev/disk/by-path/ | grep iscsi
   ```

4. Log out cleanly.

   ```bash
   sudo umount /mnt/lun; sudo iscsiadm -m node --logout
   ```

## Common mistakes

### Same LUN mounted by two hosts

Cause: it looks like a shared disk.

Fix: ext4 and XFS are not cluster filesystems. Use a clustered filesystem, or one host at a time. This mistake destroys data.

### Disk disappears after reboot

Cause: `node.startup` not set to automatic.

Fix: set it, and ensure `iscsid` is enabled.

### Slow or intermittent I/O

Cause: a single path, no multipath, or a saturated link.

Fix: configure multipath and separate storage traffic.

## Security notes

- iSCSI is unauthenticated by default; enable CHAP at minimum, and isolate the network.
- Traffic is unencrypted; use IPsec or a dedicated VLAN.
- A LUN presented to the wrong initiator is a data exposure, not just a performance problem.
- The target has full trust in the initiator; treat the storage network as a trusted zone with strict access control.

## Who uses this

- System administrators: SAN connectivity for database servers.
- DevOps engineers: cloud block volumes over the same model.
- Network engineers: storage fabrics and VLANs.
- Security practitioners: isolation and authentication of storage traffic.
- Support staff: "the disk vanished" after a reboot is startup policy.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Initiator package | `open-iscsi` | `iscsi-initiator-utils` |
| Target tooling | `targetcli-fb` | `targetcli` |
| Service | `iscsid` | `iscsid` |

## Exercises

**Beginner.** State the difference between iSCSI and NFS in one sentence.

**Intermediate.** Explain what happens if two hosts mount the same iSCSI LUN with ext4.

**Challenge.** Design storage for a two-node database cluster: what is shared at block level, what must be a cluster filesystem, and where the single point of failure remains.

## Knowledge check

1. What does the target export?
2. What does the initiator see?
3. What port does iSCSI use?
4. What authenticates an initiator?
5. Why is dual mounting dangerous?

## Summary and further reading

iSCSI gives a client a remote block device, and the client owns the filesystem. Authenticate with CHAP, isolate the network, set startup policy, and never mount one LUN from two ordinary hosts.

- `man 8 iscsiadm`, `man 5 iscsid.conf`, `man 5 multipath.conf`
- `man 8 targetcli`

## Navigation

Previous: [Samba](11-samba.md)
Next: [Disk quotas](13-quotas.md)
Module: [Module 08 overview](README.md)
