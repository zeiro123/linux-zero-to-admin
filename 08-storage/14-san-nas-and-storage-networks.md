---
title: SAN, NAS and storage networks
module: 08
lesson: 14
difficulty: beginner
time: 20 minutes
prerequisites: [08-13]
---

# SAN, NAS and storage networks

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 08.13 |

## What you will be able to do

- Distinguish block storage, file storage and object storage.
- Explain SAN versus NAS without using the words "network" and "attached".
- Name the transport options and their trade-offs.
- Ask the capacity and performance questions that decide an architecture.

## Why it matters

Most storage decisions are made once and lived with for years. Choosing file storage where block is needed, or the reverse, is a decision about whether your database can use it at all.

The terminology is also a job-interview staple, and the words are used loosely by vendors.

## In plain language

Block storage is a disk: the client makes a filesystem on it. iSCSI, Fibre Channel and local disks are block.

File storage is a share: the server owns the filesystem and clients mount it. NFS and SMB are file.

Object storage is a bucket: HTTP, immutable objects, no filesystem.

## Technically

| | Block | File | Object |
|---|---|---|---|
| Client sees | A disk | A directory | An API |
| Filesystem owned by | Client | Server | Neither |
| Typical | SAN, iSCSI, FC, local | NAS, NFS, SMB | S3-compatible |
| Concurrency | Single writer unless clustered | Many clients | Many clients |
| Latency | Lowest | Higher | Highest |
| Use | Databases, VM images | Home directories, shares | Backups, media, logs |

Fibre Channel is a dedicated fabric with HBAs and switches; iSCSI carries the same SCSI commands over TCP. NAS appliances are file servers with their own operating system and snapshots.

## Diagram

```mermaid
flowchart LR
    S[Storage] --> B[Block: LUN]
    S --> F[File: export]
    S --> O[Object: bucket]
    B --> Bc[Client formats it]
    F --> Fc[Server manages it]
    O --> Oc[HTTP API]
```

Who owns the filesystem decides which is which.

## Commands

### Identifying what you have

```bash
findmnt -no SOURCE,FSTYPE /data 2>/dev/null
lsblk -o NAME,SIZE,TYPE,TRAN | head -6
```

Line by line: `FSTYPE` of `nfs` or `cifs` means file storage; an ordinary `ext4` on a device with `TRAN` of `iscsi` or `fc` means block storage over a fabric. `TRAN` shows the transport for the device, which is the fastest way to tell a SAN LUN from a local disk.

## Files and configuration

| Item | Meaning |
|---|---|
| LUN | A block device presented by a SAN |
| Export | A directory presented by a NAS |
| HBA | Host bus adapter for Fibre Channel |
| IQN | iSCSI qualified name |
| Snapshot | Appliance-level copy, not a backup |
| Multipath | Several paths to one LUN |

## Guided walkthrough

1. Classify every mounted filesystem on a host.

   ```bash
   findmnt -rno TARGET,FSTYPE,SOURCE | awk '{print $2, $3}' | sort | uniq -c | sort -rn | head -6
   ```

2. Identify transports.

   ```bash
   lsblk -d -o NAME,SIZE,TRAN,ROTA
   ```

3. Decide what the application needs.

   Write one line for each of three workloads: a PostgreSQL database, a team's shared documents, and nightly backups. For each, name block, file or object, and why.

## Common mistakes

### Database on NFS because it is easier

Cause: it works in a test.

Fix: latency and locking semantics make it a poor fit; block storage is the normal choice.

### Treating a NAS snapshot as a backup

Cause: it is a copy in time.

Fix: same failure domain. Snapshots help with accidental deletion, not with the appliance being lost.

### Assuming iSCSI is slower than Fibre Channel

Cause: the words sound different.

Fix: modern 25/100 GbE iSCSI competes; the deciding factors are usually cost, skills and latency requirements.

### Buying capacity without asking about IOPS

Cause: terabytes are easy to compare.

Fix: random IOPS and latency decide whether a workload is usable; capacity alone does not.

## Security notes

- Storage networks should be separate VLANs or fabrics, with initiator allowlists.
- Data on a SAN is unprotected unless encrypted at the host (LUKS) or in the array.
- Multipath misconfiguration can expose the same LUN twice, which invites corruption.
- Object storage needs credential and bucket policy review like any other API.

## Who uses this

- System administrators: choosing what to mount.
- DevOps engineers: cloud block volumes are the same model.
- Network engineers: fabrics and zoning.
- Security practitioners: isolation and encryption boundaries.
- Support staff: "which storage is this" is answered by `TRAN` and `FSTYPE`.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `multipath-tools` | package | package |
| FC tooling | `sg3-utils` | `sg3-utils` |
| iSCSI | `open-iscsi` | `iscsi-initiator-utils` |

## Exercises

**Beginner.** Classify NFS, iSCSI and S3 as block, file or object.

**Intermediate.** Given a host, list its mounted filesystems and mark which are file storage.

**Challenge.** Choose storage for a virtualisation cluster of three hosts running ten VMs each: block or file, which protocol, and what the failure domain is.

## Knowledge check

1. Who owns the filesystem in block storage?
2. What does `TRAN` tell you?
3. What is a LUN?
4. Why is a NAS snapshot not a backup?
5. What decides whether a workload is usable besides capacity?

## Summary and further reading

Block, file and object differ in who owns the filesystem and in what protocol you speak. Ask about IOPS and latency before capacity, and keep storage on its own network.

- `man 8 lsblk`, `man 8 multipath`
- `man 5 exports`, `man 8 iscsiadm`

## Navigation

Previous: [Disk quotas](13-quotas.md)
Next: [Disk troubleshooting](15-disk-troubleshooting.md)
Module: [Module 08 overview](README.md)
