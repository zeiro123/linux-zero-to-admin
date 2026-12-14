---
title: NFS
module: 08
lesson: 10
difficulty: intermediate
time: 30 minutes
prerequisites: [08-09]
---

# NFS

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 08.09 |

## What you will be able to do

- Export a directory and mount it from another host.
- Read the export options that matter for safety.
- Explain root squash and why `no_root_squash` is a finding.
- Diagnose a hung mount instead of rebooting through it.

## Why it matters

NFS is the default file sharing protocol between Linux systems, and it fails in a distinctive way: the client hangs rather than returning an error. Every administrator eventually meets a process stuck in `D` state because the server is unreachable.

## In plain language

The server exports a directory. The client mounts it as if it were local, over the network.

Permissions are enforced by the server, using the UID and GID the client sends.

## Technically

NFSv4 is the current default: a single port (2049), no separate mount protocol, and a pseudo-filesystem root. Export rules live in `/etc/exports` on the server; the client mounts `server:/export`.

Options that matter: `ro`, `rw`, `sync`, `root_squash` (default), `no_root_squash`, `all_squash`, `no_subtree_check`, `sec=sys` or `sec=krb5`.

## Diagram

```mermaid
flowchart LR
    S[NFS server exports] --> N[Network port 2049]
    N --> C[Client mounts]
    C --> K[Kernel VFS]
    K --> A[Application sees files]
```

The client's filesystem calls become RPCs to the server.

## Commands

### Server side

```bash
mkdir -p /srv/share
printf '/srv/share 192.168.56.0/24(rw,sync,no_subtree_check)\n' | sudo tee /etc/exports
sudo exportfs -ra
sudo exportfs -v
```

Line by line: the export names a network, not a host, so any client in that range may mount; `rw,sync` writes through; `no_subtree_check` avoids a class of failures with moved files at the cost of weaker validation. `exportfs -ra` re-reads the file without a restart.

### Client side

```bash
sudo mkdir -p /mnt/share
sudo mount -t nfs 192.168.56.10:/srv/share /mnt/share
findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS /mnt/share
```

Line by line: the server's export path is relative to its pseudo-root. `findmnt` shows the negotiated version and options, which is the first thing to check when behaviour differs from expectation.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/exports` | Server export table |
| `/etc/nfs.conf` | Server and client defaults |
| `/etc/fstab` | Persistent client mount |
| `/proc/mounts` | Current mounts |
| `showmount -e SERVER` | List exports |

## Guided walkthrough

These require two VMs; the sandbox has no NFS kernel module, so nothing below was executed here.

1. On the server, export and verify.

   ```bash
   sudo apt install nfs-kernel-server
   sudo exportfs -ra; sudo exportfs -v; sudo showmount -e localhost
   ```

2. On the client, mount with a short timeout so a broken server does not hang the boot.

   ```bash
   sudo mount -t nfs -o soft,timeo=50,retrans=2 192.168.56.10:/srv/share /mnt/share
   ```

3. Prove permission mapping.

   ```bash
   sudo -u nobody touch /mnt/share/x; ls -ln /mnt/share/x
   ```

4. Remove the mount without rebooting.

   ```bash
   sudo umount -f /mnt/share || sudo umount -l /mnt/share
   ```

## Common mistakes

### Client hangs and `umount` fails

Cause: a server that stopped answering, and a hard mount that waits forever.

Fix: `umount -f`, then `-l` (lazy). Use `soft` mounts for anything that must not block boot.

### `no_root_squash` left on

Cause: it makes testing easier.

Fix: it lets a client's root write as root on the server. Remove it except for specific, justified cases.

### Export not visible after editing

Cause: the file was edited but not re-exported.

Fix: `exportfs -ra`, then `exportfs -v` to confirm.

### Permissions behave differently for different users

Cause: the client sends numeric UIDs and the server maps them to its own accounts.

Fix: coordinate UIDs across hosts, or use Kerberos (`sec=krb5`).

## Security notes

- NFS without Kerberos authenticates by IP and trusts the client's UID; a compromised client is a compromised share.
- `root_squash` is the default and should stay.
- Export to specific hosts or networks, never `*` with `rw`.
- NFS traffic is unencrypted unless you use `sec=krb5p` or a tunnel.

## Who uses this

- System administrators: shared storage between Linux hosts.
- DevOps engineers: shared volumes in virtualised environments.
- Network engineers: storage traffic on its own VLAN.
- Security practitioners: authentication and encryption gaps.
- Support staff: "the share is frozen" is this lesson.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Server package | `nfs-kernel-server` | `nfs-utils` |
| Client package | `nfs-common` | `nfs-utils` |
| Firewall service | `nfs` | `nfs` |

## Exercises

**Beginner.** Write an export line that shares `/srv/share` read-only to one subnet.

**Intermediate.** Explain the difference between `soft` and hard mounts in terms of a process that hangs.

**Challenge.** Design NFS for a web cluster: export options, UID strategy, mount options, and how you would prevent a dead server from stalling every boot.

## Knowledge check

1. Which port does NFSv4 use?
2. What does `root_squash` do?
3. What is the risk of `no_root_squash`?
4. What does `exportfs -ra` do?
5. Why can a broken NFS server hang a client?

## Summary and further reading

NFS exports directories over the network and enforces permissions by UID. Keep root squash, export narrowly, prefer soft mounts where hangs are unacceptable, and remember the traffic is unauthenticated without Kerberos.

- `man 5 exports`, `man 8 exportfs`, `man 5 nfs`
- `man 8 mount.nfs`

## Navigation

Previous: [LUKS encryption](09-luks-encryption.md)
Next: [Samba](11-samba.md)
Module: [Module 08 overview](README.md)
