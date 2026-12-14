---
title: A file server
module: 12
lesson: 08
difficulty: intermediate
time: 30 minutes
prerequisites: [12-07]
---

# A file server

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 12.07 |

## What you will be able to do

- Choose between NFS and SMB for a given client population.
- Design share permissions so that the group, not the person, owns access.
- Explain how quotas and backups interact with shares.

## Why it matters

File shares are where permissions, quotas and backups meet. A share that works for the person who built it often fails for everyone else, because the design was personal rather than group-based.

## In plain language

NFS is the Linux-native file share; SMB is the one Windows speaks natively and Linux speaks well. Both rely on the server's filesystem permissions, not on their own idea of ownership.

## Technically

| | NFS | SMB |
|---|---|---|
| Auth | IP plus UID (or Kerberos) | SMB passwords |
| Best for | Linux to Linux | Mixed Windows |
| Permissions | Server UID/GID | Linux mode plus Samba masks |

For both, the reliable design is: one group owns the share, SGID on the directory keeps the group, and the sticky bit protects members from each other.

## Diagram

```mermaid
flowchart LR
    U[users in group] --> S[share dir 2770]
    S --> F[new files inherit group]
    Q[quota] --> S
    B[backup] --> S
```

Group ownership plus SGID is what makes a share predictable.

## Commands

### The permission design, proven

```bash
sudo mkdir -p /srv/share; sudo chgrp staff /srv/share; sudo chmod 2770 /srv/share
ls -ld /srv/share
```

```text
drwxrws--- 2 root staff 4096 Dec 14 09:10 /srv/share
```

Line by line: `2770` is SGID plus group write; the `s` in the group position means new files inherit `staff`. This is the same mechanism as lesson 05.07, applied to a share rather than a project directory.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/exports` | NFS exports |
| `/etc/samba/smb.conf` | SMB shares |
| `/etc/fstab` | Client mounts |
| `/etc/security/limits.conf` | Not a quota; quotas are per filesystem |

## Guided walkthrough

1. Build the group-owned share and prove inheritance.

   ```bash
   sudo groupadd -f staff; sudo mkdir -p /srv/share; sudo chgrp staff /srv/share; sudo chmod 2770 /srv/share
   sudo -u nobody touch /srv/share/test 2>/dev/null || echo "no access, as designed"
   ```

2. Export it read-write to one subnet and validate.

   ```bash
   echo '/srv/share 10.0.1.0/24(rw,sync,root_squash)' | sudo tee /etc/exports
   sudo exportfs -ra; sudo exportfs -v
   ```

3. Configure an SMB share with masks that preserve the group.

   ```text
   [share]
      path = /srv/share
      valid users = @staff
      create mask = 0660
      directory mask = 2770
      force group = staff
   ```

4. Set a quota so one user cannot fill it (lesson 08.13).

## Common mistakes

### Per-user ownership on a shared share

Cause: files were created before the group design existed.

Fix: `chgrp -R` and SGID, then fix existing files with `find`.

### Root squashed and unable to write

Cause: `root_squash` maps root to `nobody`.

Fix: that is the point. Use a dedicated account or `all_squash` with an anonymous mapping if the share is truly public.

### Backups copy the share but not the permissions

Cause: `cp` without `-a`, or a tar without `-p`.

Fix: preserve ownership and ACLs, or the restore changes access.

### Quotas enabled after the share is full

Cause: capacity was fine until it was not.

Fix: quotas from the start; retrofitting is possible but the reporting starts empty.

## Security notes

- NFS without Kerberos trusts the client's UID; a compromised client is a compromised share.
- SMBv1 must stay off; `valid users` and `hosts allow` are the controls worth setting.
- Shares expose data to every member of the group; review membership, not just the share.
- Encryption: NFS needs `sec=krb5p` or a tunnel; SMB3 supports encryption.

## Who uses this

- System administrators: departmental shares.
- DevOps engineers: artifact and build shares.
- Network engineers: configuration repositories.
- Security practitioners: access reviews.
- Support staff: "the share is read-only" triage.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| NFS server | `nfs-kernel-server` | `nfs-utils` |
| Samba service | `smbd` | `smb` |
| Quota tools | `quota` | `quota` |

## Exercises

**Beginner.** Create a group-owned share with SGID and prove new files inherit the group.

**Intermediate.** Export it with root squash and explain what a root client sees.

**Challenge.** Design shares for three departments with one backup system, and state where quotas and access reviews fit.

## Knowledge check

1. What does SGID do on a share directory?
2. Which protocol suits a mixed Windows estate?
3. What does `root_squash` do?
4. Why must backups preserve ownership?
5. What controls SMB access besides the share definition?

## Summary and further reading

Shares are group ownership, SGID and masks, with quotas and backups designed in. Cross-reference lessons 08.10 to 08.13 for the mechanics.

- `man 5 exports`, `man 5 smb.conf`
- `man 8 exportfs`

## Navigation

Previous: [A DHCP server](07-dhcp-server.md)
Next: [PostgreSQL basics](09-postgresql.md)
Module: [Module 12 overview](README.md)
